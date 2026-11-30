"""Display your Homework 3 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "a779c75b0d83330e5d8dda4122a1cf0f"
GRADE_HASH = "0b1a3a937ae16ee8016fc9d5e9d27c590297a82eba333ee452451ba7d1c60437"

# Match the stored hash against each possible whole-number mark.
for mark in range(101):
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 3: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
