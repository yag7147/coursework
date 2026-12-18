---
name: course-segment
description: >-
  Incrementally scan a course folder in originals/, check the course
  segmentation log in study/<COURSE>/_index.md to skip already-processed
  originals, digest only new or changed materials, segment them into ordered
  study topics, and update the log and topic list for the study-notes skill.
  Use whenever the user asks to segment, scan, or check a course for new
  materials.
---

# Course Segmenter

Incrementally digests raw course folders in `originals/` (weekly folders, monolithic scripts, split `Folien`/`Übungsblätter`, or code repos) and maintains a clean topic list + source log in `study/<COURSE>/_index.md` so the `study-notes` skill can build notes on demand.

---

## Step 1: Read Existing Segments & Processed-Files Log

Before touching `originals/`, check if `study/<COURSE>/_index.md` already exists:

1. Read every **existing segment** already listed (`[x] [[slug|Titel]]` for built notes and `[ ] **Titel** (\`slug.md\`)` for planned segments).
2. Read the folded **processed-files log** (`> [!info]- Segmentierungs-Log`) at the bottom of `_index.md`, which records every file in `originals/<term>/<COURSE>/` that has already been checked (along with its decision: mapped to segment(s), exam info, or skipped as administrative noise).
3. Also list `study/<COURSE>/*.md` to confirm which notes already exist on disk.

---

## Step 2: Diff Against `originals/` (`originals/` is strictly read-only)

1. List all current files inside `originals/<term>/<COURSE>/` recursively along with their exact **byte size** (`find ... -printf '%s\t%P\n'`), excluding build/cache directories (`.git/`, `__pycache__/`, `.ipynb_checkpoints/`, `node_modules/`). For large code submodules (e.g., `praktikum-ds`), track by top-level exercise/module folder plus `git rev-parse --short HEAD` rather than logging hundreds of helper files.
2. Compare against the `Segmentierungs-Log` from Step 1:
   - **Already logged with matching byte size (or commit):** Skip completely—do not re-read or re-segment.
   - **New files, or logged files whose byte size/commit changed:** Queue these for digestion.
   - **Logged files that disappeared (deleted/renamed upstream):** Mark as `entfernt/umbenannt` in the log and update the affected segment's `Quellen:` line.
3. If there are no new, changed, or removed files, report that the course is already up to date and stop.

---

## Step 3: Digest Only New / Changed Materials

Process only the queued files:

- **Administrative noise (skip & log):** Moodle announcements, room/group assignments, welcome stubs, duplicate `_old` files → mark as `übersprungen (Verwaltung)` in the log so they are never checked again.
- **Exam & syllabus info:** Exam guides, `Formelsammlung`, practical exam rules → summarize briefly under `## Prüfungshinweise` and log as `Prüfungshinweis`.
- **Short/medium PDFs (slides, exercise sheets):** Check page count (`pdfinfo`) and extract text with `pdftotext` to capture titles, section numbers, and task topics.
- **Monolithic scripts/books (50+ pages):** Inspect the table of contents / outline (`pdftotext -f 1 -l 12` or chapter heading grep) to map chapter titles and exact page ranges without dumping the whole book.
- **Office docs (`.pptx`, `.docx`):** Extract slide/paragraph text via Python `zipfile` + XML parsing.
- **Jupyter notebooks (`.ipynb`):** Extract only markdown and code cells via Python `json` (strip base64 image outputs so context stays clean).
- **Binary datasets (`.jmp`, `.xlsx`, `.sav`):** Do not read raw binary bytes; log as `Datensatz` and attach to the referencing lecture or exercise segment.
- **Code or submodules (e.g., `praktikum-ds`):** Inspect directory layout, READMEs, or top-level module headers.
- **Cross-match artifacts:** Match new exercise sheets or datasets to the lecture segment they belong to (even if that segment already exists!).

Never fabricate topics, page numbers, or file paths.

---

## Step 4: Segment New Material & Update `study/<COURSE>/_index.md`

- **Concept over schedule:** Group new material into coherent, self-contained concept segments (~5–10 min reading per planned note).
  - If a new or updated file belongs to an **existing segment** (e.g., a newly synced exercise sheet or updated slide deck), append it to that segment's `Quellen:` line rather than creating a duplicate segment. If that segment is already built (`[x]`), append `*(Update offen)*` to its line so `study-notes` knows it needs a refresh.
  - Otherwise, create a new segment in logical learning order under the appropriate section heading.
- **Preserve everything already built:** Never overwrite or break existing `[x] [[slug|Titel]]` entries.
- **No dead links:** Built notes use `- [x] [[slug|Titel]]`; unbuilt segments use `- [ ] **Titel** (\`slug.md\`)` without `[[...]]`.
- **Append (or update) every newly checked file** (mapped, exam info, or skipped) with its byte size in the folded `Segmentierungs-Log` at the bottom of `_index.md` (escape any literal `|` in filenames as `\|` so the Markdown table stays valid):

```markdown
---
course: <COURSE>
aliases:
  - <COURSE> Index
  - <Kursname> Übersicht
---

# <Kursname> (`<COURSE>`)

Themenübersicht und Quellenmapping für **<Kursname>**.

## <Themenblock>
- [x] [[existing-note|Bestehendes Thema]] — Kurze sachliche Einordnung des Themas.
  - Quellen: `originals/.../slides.pdf`, `originals/.../blatt01.pdf`
- [ ] **Neues Thema** (`new-topic.md`) — Kurze sachliche Einordnung des Themas.
  - Quellen: `originals/.../script.pdf` (S. 42–68), `originals/.../blatt02.pdf`

> [!info]- Segmentierungs-Log
> | Datei (`originals/...`) | Bytes | Status | Zielsegment |
> | :--- | ---: | :--- | :--- |
> | `Woche 10： .../Nichtparametrische Tests und Äquivalenztests.pdf` | 2006620 | segmentiert | `nonparametric-tests.md`, `equivalence-tests.md` |
> | `Woche 10： .../blatt09.pdf` | 157749 | segmentiert | `nonparametric-tests.md`, `equivalence-tests.md` |
> | `Allgemeines/Herzlich Willkommen!.md` | 164 | übersprungen | Verwaltung |
```

---

## Step 5: Verify & Report

1. Confirm every newly mapped source path exists under `originals/`.
2. Confirm every `[x] [[...]]` link resolves to an existing `.md` file in `study/<COURSE>/` and no `[ ]` entry uses `[[...]]`.
3. Report concisely: how many new files were checked, how many were skipped as admin noise, which new/updated segments were added, and total built vs. pending segments.
