import os

# Best One Line of Python — a deep-flatten one-liner built on anonymous
# recursion: a lambda that calls itself through self-application, so no
# function ever needs a name. It flattens arbitrarily nested lists while
# leaving non-list items (strings included) untouched.
ENTRY = "print((lambda f: f(f, [1, [2, 'hi', [3, [4]]], 5]))(lambda s, x: [y for i in x for y in (s(s, i) if isinstance(i, list) else [i])]))"

# The bounty gate wants 1–500 characters of UTF-8 text; this line is 132.
assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 500

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
