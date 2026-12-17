#!/usr/bin/env bash
# Token refresh (when THI expires Moodle token): sign in at moodle.thi.de, open
# https://moodle.thi.de/admin/tool/mobile/launch.php?service=moodle_mobile_app&passport=12345&urlscheme=moodledl
# copy moodledl://token=... from Network Location header, then run:
#   /home/yannick/Coursework/maintenance/.venv/bin/moodle-dl -p /home/yannick/Coursework/maintenance/moodle-dl -nt -sso
set -u
umask 027

BASE="/home/yannick/Coursework"
MOODLE_DL="$BASE/maintenance/.venv/bin/moodle-dl"
MOODLE_CFG="$BASE/maintenance/moodle-dl"
PROPRA_REPO="$BASE/originals/sem1/PROPRA_DS/praktikum-ds"

exec 9>"/tmp/coursework-sync.lock"
flock -n 9 || { echo "Sync already running; exiting." >&2; exit 0; }

echo "=== Sync started: $(date -Is) ==="

# Wait up to 60s for network (handles wake-from-sleep); exit early if offline
net_ok=0
for _ in $(seq 1 12); do
    if curl -fsS --head --connect-timeout 3 --max-time 5 https://moodle.thi.de/ >/dev/null 2>&1; then
        net_ok=1; break
    fi
    sleep 5
done

if [ "$net_ok" -eq 0 ]; then
    echo "WARNING: moodle.thi.de unreachable after 60s; skipping sync."
    exit 124
fi

git_rc=0 moodle_rc=0 github_rc=0

# 1. PROPRA_DS GitLab repo
if [ -e "$PROPRA_REPO/.git" ]; then
    timeout 60s git -C "$PROPRA_REPO" pull --ff-only || git_rc=$?
fi

# 2. Moodle download (recover stale lock if needed)
if [ -f "$MOODLE_CFG/running.lock" ] && ! pgrep -f "moodle-dl.*maintenance/moodle-dl" >/dev/null 2>&1; then
    rm -f "$MOODLE_CFG/running.lock"
fi
timeout 12m "$MOODLE_DL" -p "$MOODLE_CFG" -mpd 1 -mpac 2 -iye || moodle_rc=$?

# 3. Commit & push workspace to GitHub
if [ -d "$BASE/.git" ]; then
    export GIT_SSH_COMMAND="ssh -i /home/yannick/.ssh/id_ed25519 -o BatchMode=yes -o StrictHostKeyChecking=accept-new"
    git -C "$BASE" add -A
    if ! git -C "$BASE" diff --cached --quiet; then
        git -C "$BASE" commit -m "Auto-sync: $(date -Is)" || github_rc=$?
    fi
    if [ "$github_rc" -eq 0 ]; then
        if timeout 2m git -C "$BASE" pull --rebase origin main; then
            ahead="$(git -C "$BASE" rev-list --count origin/main..HEAD 2>/dev/null || echo 1)"
            [ "$ahead" -gt 0 ] && { timeout 5m git -C "$BASE" push origin main || github_rc=$?; }
        else
            github_rc=$?
            git -C "$BASE" rebase --abort >/dev/null 2>&1 || true
        fi
    fi
fi

echo "=== Sync finished: $(date -Is) (git=$git_rc moodle=$moodle_rc github=$github_rc) ==="
[ "$git_rc" -eq 0 ] && [ "$moodle_rc" -eq 0 ] && [ "$github_rc" -eq 0 ]
