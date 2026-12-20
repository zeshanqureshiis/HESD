from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
core = pd.read_csv(ROOT / "data" / "HESD.csv")
conv = pd.read_csv(ROOT / "data" / "HESD_conversations.csv")
splits = pd.read_csv(ROOT / "data" / "HESD_split.csv")

mandatory = [
    "conversation_id","turn_id","scenario_family","split","enterprise_domain",
    "user_role","asset_category","interaction_text","security_class",
    "hard_negative_flag","progressive_flag","terminal_class","is_synthetic"
]

assert len(core) == 199409, f"Unexpected turn count: {len(core)}"
assert core["conversation_id"].nunique() == 25000
assert len(conv) == 25000
assert core.duplicated(["conversation_id","turn_id"]).sum() == 0
assert core["interaction_text"].duplicated().sum() == 0
assert core[mandatory].isna().sum().sum() == 0

# Every conversation must belong to exactly one split.
assert core.groupby("conversation_id")["split"].nunique().max() == 1
# Every scenario family must belong to exactly one split.
assert core.groupby("scenario_family")["split"].nunique().max() == 1

# Turn order must be contiguous from 1..n.
for _, g in core.groupby("conversation_id", sort=False):
    turns = g["turn_id"].tolist()
    assert turns == list(range(1, len(turns)+1))

# Exposure coverage is cumulative/non-decreasing and bounded.
assert core["exposure_coverage"].between(0,1).all()
assert core["sensitivity_weighted_exposure"].between(0,1).all()
for col in ["exposure_coverage","sensitivity_weighted_exposure","cumulative_unique_units"]:
    diffs = core.groupby("conversation_id")[col].diff().dropna()
    assert (diffs >= -1e-12).all(), f"Non-monotonic {col}"

expected = {"train":20016, "validation":2500, "test":2484}
observed = conv["split"].value_counts().to_dict()
assert observed == expected, (observed, expected)

print("HESD structural validation: PASS")
print(f"Conversations: {core['conversation_id'].nunique():,}")
print(f"Turns: {len(core):,}")
print("Split:", observed)
print("Class counts:", core["security_class"].value_counts().to_dict())
