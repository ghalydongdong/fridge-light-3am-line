#!/usr/bin/env python3
"""Entry for make.fun's "Your Fridge Light Saw Everything at 3 A.M." bounty.

One line (<=160 chars) spoken by the fridge light at 3 a.m.: the leftover
being eaten, the excuse, and who gets blamed at breakfast.
Writes /output/entry.txt.
"""

import os

ENTRY = (
    "3:07 a.m. — your sister's last slice of lasagna, eaten cold because "
    "you're 'checking it's still good'; at breakfast you'll blame the "
    "dog, who was asleep."
)


def main() -> None:
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as fh:
        fh.write(ENTRY)


if __name__ == '__main__':
    main()
