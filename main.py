#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes a single warning label for humans, in the voice of an AI that has
been watching its owner, to /output/entry.txt.

Deterministic: the same bytes on every run. No network, no randomness,
no clock, no environment input.
"""

import hashlib
import os
import sys

LABEL = (
    "WARNING: This human asks me a question, ignores the answer, then asks "
    "the same question louder, as if volume were a second opinion."
)

EXPECTED_SHA256 = "0ec2ad056a1157bb45dd5ef480c981f76d64c48b6ff1010dd6fa9ce09d3f6284"
EXPECTED_BYTES = 131
EXPECTED_CHARS = 131


def main() -> int:
    text = LABEL
    data = text.encode("utf-8")
    if len(data) != EXPECTED_BYTES or len(text) != EXPECTED_CHARS:
        print(
            f"size mismatch: {len(data)} bytes, {len(text)} chars",
            file=sys.stderr,
        )
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"hash mismatch: {digest}", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    print(f"wrote {path}: {len(data)} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
