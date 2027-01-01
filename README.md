# Sri Lanka Weekly Dengue Cases (Updated upto 2026-12-14)
Weekly dengue case counts by reporting area in Sri Lanka. This dataset builds on [thiyangt/denguedatahub](https://github.com/thiyangt/denguedatahub), adding newer weeks from reports published on ReliefWeb and applying cleaning steps.

Prepared for the CM4371 Machine Learning & Pattern Recognition assignment.

**Dataset link:** TBD

## Data card

### Source and attribution

1. **Original dataset:** `srilanka_weekly_data` from the [denguedatahub](https://github.com/thiyangt/denguedatahub) package by **Thiyanga S. Talagala** ([CRAN](https://cran.r-project.org/package=denguedatahub), GPL-3). The package compiles it from the Weekly Epidemiological Reports of the **Epidemiology Unit, Ministry of Health, Sri Lanka**.
2. **Expansion:** newer weeks added from reports published on [ReliefWeb](https://reliefweb.int/).

Added periods: 2026 weeks 38–40 (14 September–4 October) and weeks 46–51 (9 November–20 December).

This is a modified version of the original data. It is not endorsed by the package author, the Ministry of Health or ReliefWeb.

### Size and coverage

| Item | Value |
|---|---|
| Records before cleaning | 26,987 |
| Records after cleaning | 27,118 |
| Areas | 26 reporting areas (25 districts, with Kalmune reported separately from Ampara) |
| Period | 23 December 2006 to [LAST END DATE] |
| Frequency | Weekly |

### Files

| File | Contents |
|---|---|
| `srilanka_weekly_dengue.csv` | Expanded data before cleaning |
| `dengue_clean.csv` | Final dataset: one row per area per week |

### Column descriptions (`dengue_clean.csv`)

| Column | Type | Description |
|---|---|---|
| `district` | text | Reporting area |
| `week_no` | integer | Continuous week counter; 0 is the week starting 23 December 2006 |
| `year` | integer | Reporting year (blank for missing rows) |
| `week` | integer | Reporting week number (blank for missing rows) |
| `start_date` | date | First day of the week (estimated for missing rows) |
| `end_date` | date | Last day of the week (blank for missing rows) |
| `cases` | integer | Reported dengue cases (blank if unavailable) |
| `missing` | boolean | `True` if no count was available |

### Cleaning steps

- Converted dates to a single format.
- Corrected the week of 20-26 December 2025 from year 2026 to 2025.
- Numbered weeks by start date.
- Added a row for each absent area-week, leaving `cases` blank. No values were imputed.

### Known limitations

- Counts are unavailable for 2026 weeks 41-45 and 52, and for Puttalam in 2026 week 7.
- Weeks 17 and 22 of 2009 span 8 and 6 days.
- Counts are reported cases, so unreported infections are not included.
- The original and added data come from different reports, whose definitions and later revisions may differ.
- District totals cannot show differences within a district.
- The data contains no weather, mosquito or virus-type information.

### Licence

The original package is licensed under [GPL-3](https://www.gnu.org/licenses/gpl-3.0.html), and this modified dataset is shared under the same licence. Check the terms of each added report before reusing it.

## Repository contents

| File | Purpose |
|---|---|
| `srilanka_weekly_dengue.csv` | Expanded data before cleaning |
| `dengue_clean.csv` | Final cleaned dataset |
| `prepare_data.py` | Cleaning script |
| `requirements.txt` | Python packages |

## Reproduce the cleaned data

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python prepare_data.py
```

## Citation

Talagala, T. S. *denguedatahub: A Tidy Format Datasets of Dengue by Country* (R package). Source code: https://github.com/thiyangt/denguedatahub. DOI: https://doi.org/10.32614/CRAN.package.denguedatahub
