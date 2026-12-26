"""Write the one-line review entry for the make.fun bounty.

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
not only whitespace. The line is a critic-style review of the writer's
own 2026: a quoted landlord text sets up suspense, and the final clause
reveals the narrator signed the lease renewal before even opening it.
"""

import os

ENTRY = (
    'A masterclass in suspense: my landlord texted "we need to talk" '
    "in June, and I signed the lease renewal before opening it."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    payload = ENTRY.encode("utf-8")
    assert payload.decode("utf-8") == ENTRY, "entry must round-trip as UTF-8"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)


if __name__ == "__main__":
    main()
