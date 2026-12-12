# Workspace Reorganization Log — 2026-12-06

**Desktop Backup Location:** `/home/yannick/Desktop/Coursework_Backup_2026-12-06/`
*(Contains complete pre-migration copies of `originals/general/`, `originals/sem1/STA_DS`, `originals/sem1/STAPRA_DS`, archived `Events/` & `.desktop` files, `study/sem1/{STA_DS,STAPRA_DS}`, and `maintenance/moodle-dl/{config.json,moodle_state.db}` with `0700`/`0600` permissions.)*

---

## Exact Changes Made

### 1. Moved `DEADLINES.md` Out of `originals/`
| Old Path | New Path |
|:---------|:---------|
| `/home/yannick/Coursework/originals/general/DEADLINES.md` | `/home/yannick/Coursework/study/DEADLINES.md` |

- Updated `.gitignore` to remove the `!originals/general/DEADLINES.md` exception so `originals/` is 100% immutable raw files.

### 2. Consolidated `Statistik` (Meintrup `2049`) & Separated `STA_HUBER` (Huber `9983`)
| Item | Old | New |
|:-----|:----|:----|
| Moodle course `2049` (Meintrup — live WS 26/27 `STA_DS` + `STAPRA_DS`) | `originals/sem1/STA_DS` | `originals/sem1/Statistik` |
| Moodle course `9983` (Huber — WS 25/26 extra archive + WS 26/27 Python tile) | `originals/sem1/STAPRA_DS` (53 files) | `originals/sem1/STA_HUBER` (53 files) |
| Study folders (`STA_DS` + `STAPRA_DS`, both empty) | `study/sem1/STA_DS`, `study/sem1/STAPRA_DS` | `study/sem1/Statistik` |
| `maintenance/moodle-dl/config.json` | `"2049" -> "STA_DS"`, `"9983" -> "STAPRA_DS"` | `"2049" -> "Statistik"`, `"9983" -> "STA_HUBER"` |
| `maintenance/moodle-dl/moodle_state.db` | 53 rows pointing to `/originals/sem1/STAPRA_DS/...` | Updated atomically to `/originals/sem1/STA_HUBER/...` |

### 3. Archived "Useful Later" Files Into `originals/later/`
- **8 future-semester degree PDFs** moved from `originals/general/` → `originals/later/degree_future/`:
  - `MHB_BA_WPF_WS26_27.pdf`
  - `Info_FW_F_cher_WS_26_Infoveranstaltung.pdf`
  - `Info_FW_F_cher_SS_26_Infoveranstaltung.pdf`
  - `Anleitung_f_r_die_Wahl_der_AW-FW-F_cher_in_PRIMUSS.pdf`
  - `Internship_Infosession_YS_general_SS2025.pdf`
  - `Praxis_im_Studium_Vortrag_24-04-24_003_.pdf`
  - `Hinweise_zur_Abschlussarbeit_DE_Stand_12_2024.pdf`
  - `F_cheranerkennungsliste_-_Fakult_t_WI_Stand_06.10.2025_.pdf`
- **31 Moodle calendar/link extras** moved → `originals/later/moodle_misc/` (and disabled `download_calendars: false`, `write_link: false` in `config.json`; removed those 31 disabled-type rows from `moodle_state.db` so `moodle-dl` won't warn or re-download them):
  - `originals/sem1/MA1_DS/Events/` (16 `.html` files) → `originals/later/moodle_misc/MA1_DS/Events/`
  - `originals/sem1/PROPRA_DS/Events/` (13 `.html` files) → `originals/later/moodle_misc/PROPRA_DS/Events/`
  - `originals/sem1/BWLVWL_DS/Vorlesungsteil 2 - VWL/Erklärvideo VPI und Inflation.desktop` → `originals/later/moodle_misc/BWLVWL_DS/`
  - `originals/sem1/PROPRA_DS/Allgemeines/Kurs-Repository (alle Materialien).desktop` → `originals/later/moodle_misc/PROPRA_DS/`

---

## How to Revert (If Needed)

```bash
BKP="/home/yannick/Desktop/Coursework_Backup_2026-12-06"
CW="/home/yannick/Coursework"

# 1. Restore Moodle config & state DB
cp -a "$BKP/maintenance_moodle_dl/config.json" "$CW/maintenance/moodle-dl/config.json"
cp -a "$BKP/maintenance_moodle_dl/moodle_state.db" "$CW/maintenance/moodle-dl/moodle_state.db"

# 2. Restore Statistik / STAPRA folders
rm -rf "$CW/originals/sem1/Statistik" "$CW/originals/sem1/STA_HUBER" "$CW/study/sem1/Statistik"
cp -a "$BKP/originals_sem1/STA_DS" "$BKP/originals_sem1/STAPRA_DS" "$CW/originals/sem1/"
cp -a "$BKP/study_sem1/STA_DS" "$BKP/study_sem1/STAPRA_DS" "$CW/study/sem1/"

# 3. Restore originals/general & archived Moodle misc files
cp -a "$BKP/originals_general/"* "$CW/originals/general/"
rm -f "$CW/study/DEADLINES.md"
cp -a "$BKP/originals_sem1/MA1_DS_Events" "$CW/originals/sem1/MA1_DS/Events"
cp -a "$BKP/originals_sem1/PROPRA_DS_Events" "$CW/originals/sem1/PROPRA_DS/Events"
cp -a "$BKP/originals_sem1/Erklärvideo VPI und Inflation.desktop" "$CW/originals/sem1/BWLVWL_DS/Vorlesungsteil 2 - VWL/"
cp -a "$BKP/originals_sem1/Kurs-Repository (alle Materialien).desktop" "$CW/originals/sem1/PROPRA_DS/Allgemeines/"
rm -rf "$CW/originals/later"
```

---

### Follow-Up Rename (2026-12-06 23:19)
- Renamed `originals/sem1/Statistik` → `originals/sem1/STA_DS` and `study/sem1/Statistik` → `study/sem1/STA_DS`, and updated `"2049"` in `config.json` to `"overwrite_name_with": "STA_DS"` (matching the `*_DS` naming scheme).
