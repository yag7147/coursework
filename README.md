# Coursework — B.Eng. Data Science in Technik und Wirtschaft (THI)

Personal coursework, condensed Obsidian study notes (`study/`), raw Moodle downloads (`originals/`), agent rules (`AGENTS.md`, `.agents/`), and automated sync tooling (`maintenance/`).

> **For LLMs & coding agents:** Read [AGENTS.md](AGENTS.md) first for workspace rules, exam contracts, and operating constraints.

---

## 1. Fresh Windows Setup (PowerShell)

### Install Git & set identity
```powershell
winget install --id Git.Git -e
```
Close and reopen PowerShell, then configure Git (including Windows-safe long paths and UTF-8 filenames):
```powershell
git config --global user.name "yag7147"
git config --global user.email "yag7147@thi.de"
git config --global core.longpaths true
git config --global core.quotepath false
```

### Generate an SSH key & add it to GitHub
```powershell
ssh-keygen -t ed25519 -C "yag7147@thi.de"
Get-Content "$env:USERPROFILE\.ssh\id_ed25519.pub" | Set-Clipboard
```
Open https://github.com/settings/ssh/new, give it a title (e.g. `Coursework Windows`), paste (`Ctrl+V`), and click **Add SSH key**.

### Clone the repository (with submodules)
```powershell
cd $HOME
git clone --recursive git@github.com:yag7147/coursework.git
```
*(Type `yes` if prompted to trust GitHub's host key.)*

---

## 2. Linux / macOS Setup

```bash
git config --global user.name "yag7147"
git config --global user.email "yag7147@thi.de"
ssh-keygen -t ed25519 -C "yag7147@thi.de"
cat ~/.ssh/id_ed25519.pub   # add at https://github.com/settings/ssh/new
git clone --recursive git@github.com:yag7147/coursework.git
```

---

## 3. Day-to-Day Multi-Device Workflow

Always pull before editing and push when done:
```bash
git pull --rebase
# ... work on notes or code ...
git add -A
git commit -m "Update notes"
git push
```

The primary Linux machine runs an automated `systemd` timer (`Mon & Sat 02:30`) via [maintenance/sync.sh](maintenance/sync.sh) that pulls `PROPRA_DS`, runs `moodle-dl`, commits new materials, and pushes to `origin/main`.

---

## 4. What to Watch Out For (Humans & LLMs)

### Submodule (`praktikum-ds`)
- `originals/sem1/PROPRA_DS/praktikum-ds` is a **Git submodule** pointing to `https://gitlab.com/courses_pub/praktikum-ds.git`.
- Always clone with `--recursive`. If you already cloned without it, populate it with:
  ```bash
  git submodule update --init --recursive
  ```
- Do **not** delete `.git` inside `praktikum-ds` or modify its files (`originals/` is read-only).

### Files Intentionally Excluded (`.gitignore`)
These are **not** in Git and must be recreated locally if needed:
- **Moodle credentials & sync DB:** `maintenance/moodle-dl/config.json`, `moodle_state.db`, `Cookies.txt`, `*.log`, `*.lock`. Never commit tokens or session files. Only run Moodle auto-sync on the primary Linux host (see [maintenance/README.md](maintenance/README.md) to set up or refresh a token).
- **Python virtual environments (`**/.venv/`):** Recreate per machine:
  - Coursework (`PROPRA_DS`): create a `.venv` in `study/sem1/PROPRA_DS/` and install `study/sem1/PROPRA_DS/requirements.lock.txt`.
  - Maintenance (`moodle-dl`): isolated in `maintenance/.venv/` (Linux sync host only — never mix with coursework `.venv`s).
- **Obsidian local UI state:** `.obsidian/workspace*.json` and `.obsidian/cache`. Open the repo root (or `study/`) as an Obsidian vault; plugins/settings in `.obsidian/*.json` are tracked.

### Windows-Specific Gotchas
- **Long paths & German umlauts:** `originals/` contains deeply nested Moodle folders and non-ASCII filenames (`Übungsblätter`, `Lösungsvorschläge`, etc.). Keep `core.longpaths true` enabled on Windows so checkout does not fail.
- **Line endings (LF vs CRLF):** `.gitattributes` enforces `LF` on `*.sh` files so Windows edits never break Linux bash scripts (`maintenance/sync.sh`, `.agents/skills/*/scripts/*.sh`). Do not override this.
- **Hardcoded Linux paths:** `maintenance/sync.sh` and `maintenance/systemd/` target `/home/yannick/Coursework` on Linux. Do **not** run `maintenance/sync.sh` on Windows or rewrite its Linux paths.
- **CLI dependencies for skills (`/condense`, `/verify`):** The scripts in `.agents/skills/` expect Python 3 and `pdftotext` (Poppler). On Windows, install Poppler (e.g. `winget install oschwartz10612.Poppler`) or run inside WSL if using those skills.

### Repo Size & Integrity Rules
- **`originals/` is strictly read-only:** Never edit, rename, or delete files inside `originals/`.
- **GitHub 100 MB file limit:** GitHub rejects pushes containing any single file >100 MB (and warns above 50 MB). Avoid committing large raw recordings or installers.
- **Rebase conflicts:** If `git pull --rebase` hits a conflict between your manual edits and an automated Linux Moodle sync, resolve the conflict in `study/` (never edit `originals/`), then run `git rebase --continue` and `git push`.
