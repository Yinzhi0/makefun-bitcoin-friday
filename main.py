import os

# One exact number, one concrete reason. Spot was ~$47,900 on Dec 13-14
# after a rejection at $50-51k; the Dec 9 Fed hike turned the first
# positive ETF week in six ($571M, almost all one fund, Mon-Wed) into
# $238M of outflows on Thu-Fri. With Tuesday's PPI next and no fresh
# catalyst before Friday, that fading bid argues for a lower print.
LINE = (
    "Bitcoin closes Friday, Dec 18 at $46,850: the $571M ETF inflow week "
    "was one fund for three days, and both post-hike sessions already "
    "leaked $238M."
)

# The gate requires UTF-8 text of 1 to 160 characters, not only white
# space: verify the line before writing it, so a bad line can never be
# submitted as an entry.
assert 1 <= len(LINE) <= 160, "line must be 1-160 characters"
assert LINE.strip(), "line must not be only whitespace"
# One checkable closing number, no range to hide behind.
assert "$46,850" in LINE and "Dec 18" in LINE, "line must date its number"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
