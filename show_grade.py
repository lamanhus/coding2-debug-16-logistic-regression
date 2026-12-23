"""Display your Homework 4 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "bb06382480210f466c020d5f2ed03e85"
GRADE_HASH = "e39549e64177d13b008214dcc8fe07461e11a74edc6a6a259b0fdcc859d23aa5"

# Match the stored hash against possible whole- and half-point marks.
for half_points in range(201):
    mark = f"{half_points / 2:g}"
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 4: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
