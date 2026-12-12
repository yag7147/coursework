#!/usr/bin/env bash
set -u
umask 027

BASE="/home/yannick/Coursework"
LOG_FILE="$BASE/maintenance/sync.log"
STATUS_FILE="$BASE/maintenance/last-sync.status"
LOCK_FILE="$BASE/maintenance/sync.lock"
MOODLE_DL="$BASE/maintenance/.venv/bin/moodle-dl"
MOODLE_CFG="$BASE/maintenance/moodle-dl"
MOODLE_LOCK="$MOODLE_CFG/running.lock"
PROPRA_REPO="$BASE/originals/sem1/PROPRA_DS/praktikum-ds"

# Prevent concurrent runs (atomic OS lock; auto-releases on crash/kill)
exec 9>"$LOCK_FILE"
if ! flock -n 9; then
    echo "Sync already running (locked via $LOCK_FILE); exiting." >&2
    exit 0
fi

# Rotate sync.log before opening tee (keeps last 1,000 lines; avoids subshell/tee race)
if [ -f "$LOG_FILE" ] && [ "$(wc -l < "$LOG_FILE")" -gt 1200 ]; then
    tail -n 1000 "$LOG_FILE" > "${LOG_FILE}.tmp" && mv "${LOG_FILE}.tmp" "$LOG_FILE"
fi
touch "$LOG_FILE"
chmod 644 "$LOG_FILE" 2>/dev/null || true

# Mirror all output to sync.log without spawning a subshell for variable state
exec > >(tee -a "$LOG_FILE") 2>&1

notify_fail() {
    local msg="$1"
    if command -v notify-send >/dev/null 2>&1 && [ -n "${DBUS_SESSION_BUS_ADDRESS:-}" ]; then
        notify-send -u normal "Coursework Sync Issue" "$msg" || true
    fi
}

wait_for_network() {
    local attempts=12
    local i=1
    while [ "$i" -le "$attempts" ]; do
        if curl -fsS --head --max-time 5 https://moodle.thi.de/ >/dev/null 2>&1; then
            return 0
        fi
        sleep 5
        i=$((i + 1))
    done
    return 1
}

git_rc=0
moodle_rc=0
github_rc=0

echo "=== Sync started: $(date -Is) ==="

# 1. PROPRA_DS GitLab repo (decoupled from Moodle)
if [ -d "$PROPRA_REPO/.git" ]; then
    echo "[1/3] Pulling PROPRA_DS GitLab repo..."
    if timeout 60s git -C "$PROPRA_REPO" pull --ff-only; then
        git_rc=0
    else
        git_rc=$?
        echo "WARNING: PROPRA_DS git pull failed (exit $git_rc). Check for local edits or network issues."
    fi
else
    echo "[1/3] Skipping PROPRA_DS repo (not found at $PROPRA_REPO)."
fi

# 2. Recover stale moodle-dl lock if no moodle-dl process is running
if [ -f "$MOODLE_LOCK" ] && ! pgrep -f "moodle-dl.*maintenance/moodle-dl" >/dev/null 2>&1; then
    echo "Removing stale moodle-dl lockfile ($MOODLE_LOCK)..."
    rm -f "$MOODLE_LOCK"
fi

# 3. Wait briefly for network/moodle.thi.de reachability (handles wake-from-sleep race)
echo "[2/3] Checking moodle.thi.de reachability..."
if wait_for_network; then
    echo "Running moodle-dl (-mpd 1 -mpac 2 -iye)..."
    if timeout 12m "$MOODLE_DL" -p "$MOODLE_CFG" -mpd 1 -mpac 2 -iye; then
        moodle_rc=0
    else
        moodle_rc=$?
        echo "WARNING: moodle-dl exited with code $moodle_rc."
        if [ -f "$MOODLE_LOCK" ] && ! pgrep -f "moodle-dl.*maintenance/moodle-dl" >/dev/null 2>&1; then
            rm -f "$MOODLE_LOCK"
        fi
    fi
else
    moodle_rc=124
    echo "WARNING: moodle.thi.de unreachable after 60s (offline, VPN, or rate-limit cooldown)."
fi

# 4. Commit and push workspace changes to GitHub
echo "[3/3] Syncing workspace to GitHub..."
if [ -d "$BASE/.git" ]; then
    export GIT_SSH_COMMAND="ssh -i /home/yannick/.ssh/id_ed25519 -o BatchMode=yes -o StrictHostKeyChecking=accept-new"
    git -C "$BASE" add -A
    if ! git -C "$BASE" diff --cached --quiet; then
        if git -C "$BASE" commit -m "Auto-sync: $(date -Is)"; then
            echo "Committed updated coursework files."
        else
            github_rc=$?
            echo "WARNING: GitHub auto-commit failed (exit $github_rc)."
        fi
    else
        echo "No local workspace changes to commit."
    fi

    if [ "$github_rc" -eq 0 ]; then
        if timeout 2m git -C "$BASE" pull --rebase origin main; then
            ahead="$(git -C "$BASE" rev-list --count origin/main..HEAD 2>/dev/null || echo 1)"
            if [ "$ahead" -gt 0 ]; then
                if timeout 5m git -C "$BASE" push origin main; then
                    echo "Pushed $ahead commit(s) to GitHub."
                else
                    github_rc=$?
                    echo "WARNING: GitHub push failed (exit $github_rc)."
                fi
            else
                echo "GitHub already up to date."
            fi
        else
            github_rc=$?
            git -C "$BASE" rebase --abort >/dev/null 2>&1 || true
            echo "WARNING: GitHub pull --rebase failed (exit $github_rc); aborted rebase."
        fi
    fi
else
    echo "Skipping GitHub sync (no git repo at $BASE)."
fi

echo "=== Sync finished: $(date -Is) (git=$git_rc, moodle=$moodle_rc, github=$github_rc) ==="

if [ "$git_rc" -eq 0 ] && [ "$moodle_rc" -eq 0 ] && [ "$github_rc" -eq 0 ]; then
    printf 'OK %s (git=0 moodle=0 github=0)\n' "$(date -Is)" > "$STATUS_FILE"
    exit 0
else
    printf 'FAILED %s (git=%s moodle=%s github=%s)\n' "$(date -Is)" "$git_rc" "$moodle_rc" "$github_rc" > "$STATUS_FILE"
    notify_fail "Sync failed (git=$git_rc, moodle=$moodle_rc, github=$github_rc). Check maintenance/sync.log."
    exit 1
fi
