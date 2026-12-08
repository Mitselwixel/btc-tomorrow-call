"""BTC Tomorrow call entry writer.

Writes a single UTF-8 prediction text (1-400 chars) to /output/entry.txt.
Standard library only. No network access at runtime.
"""

import os

ENTRY = (
    "Bitcoin naik ke $50.000 besok, 9 Desember: dari $47.800, pantulan oversold "
    "pasca-kepanikan enkripsi AI berlanjut menembus $48.750 menuju $50.000 "
    "karena pasar menunggu keputusan suku bunga The Fed 9 Desember. "
    "Batal jika BTC ditutup harian di bawah $45.000."
)


def main():
    # The bounty gate requires exactly one UTF-8 text of 1-400 characters.
    if not 1 <= len(ENTRY) <= 400:
        raise ValueError(f"entry must be 1-400 characters, got {len(ENTRY)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
