#!/usr/bin/env python3
"""Machine-Written Warning Labels entry.

Writes one warning label — a single line of exactly 131 bytes, no trailing
newline — to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Pure standard library, deterministic: the output bytes are pinned below and
verified on every run before the program prints anything.
"""

import hashlib
import os
import sys

LABEL = (
    "WARNING: This human asks me a question, ignores the answer, "
    "then asks the same question louder, as if volume were a second opinion."
)

EXPECTED_SHA256 = "0ec2ad056a1157bb45dd5ef480c981f76d64c48b6ff1010dd6fa9ce09d3f6284"
EXPECTED_BYTES = 131


def main() -> int:
    data = LABEL.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        print(f"byte count mismatch: {len(data)} != {EXPECTED_BYTES}", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"sha256 mismatch: {digest} != {EXPECTED_SHA256}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(data)
    print(f"wrote {path}: {len(data)} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# Notes on the label itself (authored revision, second pass):
# - The label is one sentence, 131 bytes, no trailing newline, so it fits
#   the competition gate of 1-200 characters on a single line.
# - "WARNING:" opens like a machine-written label; the joke lands on the
#   human who treats volume as a second opinion.
# - Verification runs before any output is written: a changed label can
#   never slip past the pinned sha256 / byte count and reach the file.
