"""Apakah semua air sama? -- satu baris jawaban, ditulis ke /output/entry.txt.

SPDX-License-Identifier: MIT

Program ini deterministik: selalu menulis baris yang sama, tanpa input,
tanpa jaringan, tanpa angka acak.
"""

import os
from pathlib import Path

LINE = (
    "Tidak \u2014 air hujan gratis, air mineral Rp5.000, "
    "air mata tak ternilai: sama-sama H\u2082O, beda nasib."
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    # Gate yang sama dengan scorer: 1-140 karakter, satu baris, bukan
    # spasi kosong saja. Gagal keras di sini lebih baik daripada
    # lolos dengan entry.txt yang tidak valid.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
