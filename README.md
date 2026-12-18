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

### `.agents/skills/course-segment`
Incrementally scans a course folder in `originals/` (weekly folders, monolithic scripts, split `Folien`/`Übungsblätter`, or code repos), skips already-logged files, segments only new or changed materials into ordered study topics, and maintains `study/<COURSE>/_index.md`.

- **Files:** `.agents/skills/course-segment/SKILL.md`.
- **What it does:**
  1. Reads existing segments and the folded `Segmentierungs-Log` (with exact file byte sizes) in `study/<COURSE>/_index.md` first so already-checked, unchanged files in `originals/` are skipped.
  2. Diffs paths and byte sizes against `originals/<term>/<COURSE>/` (strictly read-only) and digests only new or updated files (`pdfinfo`, `pdftotext`, code/README inspection), cross-matching exercises and datasets to their lecture segments.
  3. Adds new ordered concept segments (or appends new/updated files to existing segments, marking built `[x]` notes with `*(Update offen)*`) in `study/<COURSE>/_index.md` (`[x] [[slug|Titel]]` for built notes, `[ ] **Titel** (\`slug.md\`)` for pending ones—no dead links) and logs every checked file with its byte size in the folded `Segmentierungs-Log`.
- **How to use:**
  - *Segment a course:* `"Segment STA_DS"` or `"Scan BWLVWL_DS and segment it into topics."`
  - *Incremental update after Moodle sync:* `"Segment any new materials in STA_DS."`
  - *Hand off to `study-notes`:* Once segmented, ask `"Build the next two topics in STA_DS"` or `"Create the study note for t-tests in STA_DS"`—`study-notes` reads the mapped sources directly from `_index.md` and flips each completed segment to `[x]`.

### `.agents/skills/study-notes`
Builds or updates Obsidian-ready German concept notes in `study/<COURSE>/` directly from the segmented topic plan in `study/<COURSE>/_index.md` (running `course-segment` first if the course or new material is not yet segmented).

- **Files:** `.agents/skills/study-notes/SKILL.md` and `.agents/skills/study-notes/references/format-spec.md`.
- **What it does:**
  1. Loads `study/<COURSE>/_index.md` (calling `course-segment` first if missing/outdated) and picks either the requested segment or the next pending `- [ ]` segment(s) using their exact `slug.md` and `Quellen:` mapping.
  2. Anchors tone and terminology using a fallback chain: an existing note in the **same course** → a note from the **most closely related course** in `study/` → any existing note in `study/`.
  3. Runs sequentially for 1–2 segments, or switches to **batch mode** for 3+ segments (seeds 1 note first if the course is empty, fans out 3–5 parallel subagents writing isolated files only, then runs one coordinator pass for cross-linking, `_index.md` updates, and validation).
  4. Extracts only the segment's mapped sources without modifying `originals/` (`pdftotext -layout` / page ranges), writes full-sentence German prose with Concreteness Fading, impersonal voice, plain headings, organic folded examples, non-trivial folded recall questions, and Mermaid/SVG visuals.
- **How to use:** Antigravity loads this skill automatically whenever you ask to create, build, or update study notes (you can also name `study-notes` explicitly).
  - *From segmented index:* `"Build the next two topics in STA_DS."` or `"Create the t-tests note for STA_DS."`
  - *Monolithic script / chapter:* `"Create study notes for chapter 3 of the MA1_DS script."`
  - *Update with new material:* `"Update the STA_DS t-test note with insights from blatt07."`
  - *Tuning style:* Edit `SKILL.md` (writing/workflow rules) or `references/format-spec.md` (callouts/SVG styling). Refining a note in `study/<COURSE>/` also shapes future notes in that course automatically via Step 2.

### `.agents/skills/crosslink-notes`
Scans `study/<COURSE>/` or the entire `study/` vault and weaves restrained, bidirectional Obsidian `[[wikilinks]]` (both intra-course and cross-course) between prerequisites, counterparts, and related concepts.

- **Files:** `.agents/skills/crosslink-notes/SKILL.md`.
- **What it does:**
  1. Indexes all concept notes, bilingual `aliases`, `topics`, and `##` headings across the target scope (`study/` by default), automatically disambiguating duplicate slugs across courses with `COURSE/slug`.
  2. Inserts natural piped `[[slug|Anzeigetext]]` or safe section-level `[[slug#Abschnitt|Anzeigetext]]` links on the **first meaningful mention** of a concept—skipping frontmatter, headings, callout titles, MathJax, code/Mermaid blocks, and generic words.
  3. Verifies zero dead links, zero nested brackets, and untouched prose/tone.
- **How to use:**
  - *Whole vault:* `"Cross-link all notes in study/."`
  - *Single course:* `"Cross-link STA_DS."`

### `.agents/skills/verify-notes`
Runs a comprehensive three-layer audit on one note, a course, or the entire `study/` vault (read-only by default; fixes on request).

- **Files:** `.agents/skills/verify-notes/SKILL.md`.
- **What it checks:**
  1. **Layer 1 — Formatting, Sources & Placement:** Valid YAML frontmatter, exact source paths matching `originals/` and `_index.md`, zero dead or ambiguous `[[wikilinks]]` / SVG embeds, SVG coordinate bounds, allowed callouts/Mermaid/MathJax syntax, and zero second-person phrasing or question headings.
  2. **Layer 2 — Factual Rigor:** Re-extracts mapped `originals/` files to verify every formula, hypothesis, threshold, dataset figure, calculation, and recall-question answer, flagging omissions or ungrounded claims.
  3. **Layer 3 — Readability, Pedagogy & Vibes:** Evaluates calm full-sentence German flow, Concreteness Fading, visual value (Spatial Contiguity), organic examples, genuinely non-trivial recall questions, and restrained cross-linking against a course exemplar.
  - *Batch mode:* For 3+ notes, fans out parallel `research` subagents (one per note) so source re-verification stays clean and fast.
- **How to use:**
  - *Audit only:* `"Verify study/STA_DS/equivalence-tests.md"` or `"Verify all notes in STA_DS."`
  - *Audit and fix:* `"Verify and fix all notes in STA_DS."`

---

## Functions / Helpers

*None currently installed.*
