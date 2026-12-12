# Coursework Maintenance Runbook

All workspace automation lives in `/home/yannick/Coursework/maintenance/`, strictly isolated from coursework environments (`study/sem1/PROPRA_DS/.venv`) and raw downloads (`originals/`).

## Layout
- `.venv/` — isolated Python environment for `moodle-dl`
- `moodle-dl/config.json` (`0600`) — Moodle settings, course ID mappings, and Mobile API token (**never share or commit**)
- `moodle-dl/moodle_state.db` (`0600`) — tracks already-downloaded files so syncs are incremental
- `sync.sh` — pulls `PROPRA_DS` GitLab repo, runs `moodle-dl`, and auto-commits & pushes changes to GitHub with atomic locking (`flock`), network-wait, timeouts, log rotation, and desktop failure alerts
- `systemd/` — user `systemd` unit files symlinked into `~/.config/systemd/user/`
- `sync.log` — rolling log (auto-trimmed to last 1,000 lines)
- `last-sync.status` — 1-line summary of the most recent run (`OK` or `FAILED`)

## Common Commands

```bash
# Run a manual sync right now
/home/yannick/Coursework/maintenance/sync.sh

# Check last sync status & timer schedule
cat /home/yannick/Coursework/maintenance/last-sync.status
systemctl --user list-timers coursework-sync.timer
journalctl --user -u coursework-sync.service -n 50 --no-pager
```

## Refreshing an Expired Moodle Token
When THI eventually invalidates the Moodle Mobile token (`sync.log` will show an invalid-token error):
1. Sign into `https://moodle.thi.de` in Firefox, press `F12` → **Network** tab.
2. Open: `https://moodle.thi.de/admin/tool/mobile/launch.php?service=moodle_mobile_app&passport=12345&urlscheme=moodledl`
3. Click the red `launch.php?...` row → **Headers** → **Response Headers** → copy the `moodledl://token=...` value from `Location`.
4. Run and paste with `Ctrl+Shift+V`:
   ```bash
   /home/yannick/Coursework/maintenance/.venv/bin/moodle-dl -p /home/yannick/Coursework/maintenance/moodle-dl -nt -sso
   ```

## Switching to Semester 2 (SS 2027)
1. Update `download_path` in `maintenance/moodle-dl/config.json` to `/home/yannick/Coursework/originals/sem2`.
2. Replace `download_course_ids` and `options_of_courses` with the new SS 2027 Moodle course IDs mapped to `MA2_DS`, `StaMo_DS`, `INF2_DS`, `STAMOD_LAB_DS`, `SOFDEV_LAB_DS`, `KONPRO_DS`.
3. Create matching `originals/sem2/<CODE>/` and `study/sem2/<CODE>/` folders.
