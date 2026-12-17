# Coursework — Scripts, Skills & Functions

Reference for every custom script, skill, or function in this workspace. Kept in sync automatically whenever anything is added, changed, or removed.

---

## Scripts

### `maintenance/sync.sh`
Automated sync script for course materials and GitHub backup.

- **Trigger:** Runs automatically via `systemd` user timer (`Mon & Sat 02:30`, + up to 15m jitter, `Persistent=true`) or manually via `./maintenance/sync.sh`.
- **Units:** `maintenance/systemd/coursework-sync.service` (`Nice=10`, `IOSchedulingClass=idle`, `After=network-online.target`, 20m timeout) & `maintenance/systemd/coursework-sync.timer`.
- **What it does:**
  1. Acquires a non-blocking `flock` on `/tmp/coursework-sync.lock` (exits `0` if already running).
  2. Waits up to 60s for `https://moodle.thi.de/` (`--connect-timeout 3 --max-time 5`); exits `124` if offline.
  3. Pulls `originals/sem1/PROPRA_DS/praktikum-ds` (`git pull --ff-only`, 60s timeout).
  4. Recovers any stale `maintenance/moodle-dl/running.lock` and runs `maintenance/.venv/bin/moodle-dl -p maintenance/moodle-dl -mpd 1 -mpac 2 -iye` (12m timeout).
  5. Runs `git add -A`, commits as `Auto-sync: <timestamp>` if changed, runs `git pull --rebase origin main` (aborts cleanly on conflict), and pushes to `origin/main` if ahead.
  6. Exits `0` only if all steps succeed.
- **Dependencies:** `maintenance/.venv/`, `maintenance/moodle-dl/{config.json,moodle_state.db}` (gitignored), `~/.ssh/id_ed25519`.
- **Logs:** `journalctl --user -u coursework-sync.service` (or stdout when run manually).
- **Expired Moodle token:** Sign in at `https://moodle.thi.de`, open `https://moodle.thi.de/admin/tool/mobile/launch.php?service=moodle_mobile_app&passport=12345&urlscheme=moodledl`, copy `moodledl://token=...` from the Network `Location` header, and run:
  ```bash
  /home/yannick/Coursework/maintenance/.venv/bin/moodle-dl -p /home/yannick/Coursework/maintenance/moodle-dl -nt -sso
  ```

---

## Skills

*None currently installed.*

---

## Functions / Helpers

*None currently installed.*
