"""Clean the weekly dengue CSV and mark gaps instead of filling them."""
import pandas as pd

df = pd.read_csv("srilanka_weekly_dengue.csv")
df.columns = [c.replace(".", "_") for c in df.columns]
for c in ("start_date", "end_date"):
    df[c] = pd.to_datetime(df[c], format="mixed")

# 20-26 Dec 2025 is labelled 2026 week 53: correct the year, keep the counts
bad = (df.year == 2026) & (df.week == 53) & (df.start_date.dt.year == 2025)
df.loc[bad, "year"] = 2025

# Number the weeks by date, so irregular 6-9 day spacing doesn't matter
first = df.start_date.min()
df["week_no"] = ((df.start_date - first).dt.days / 7).round().astype(int)
assert not df.duplicated(["district", "week_no"]).any(), "two rows in one week"

# One row per district per week; absent weeks get cases = NaN (not zero)
grid = pd.MultiIndex.from_product(
    [sorted(df.district.unique()), range(df.week_no.max() + 1)],
    names=["district", "week_no"])
full = df.set_index(["district", "week_no"]).reindex(grid).reset_index()
full["missing"] = full.cases.isna()
full["start_date"] = full.start_date.fillna(
    first + pd.to_timedelta(full.week_no * 7, unit="D"))

full.to_csv("dengue_clean.csv", index=False)
gaps = full[full.missing]
print("rows:", len(full), "| missing district-weeks:", len(gaps))
print(gaps.groupby("start_date").size().to_string())