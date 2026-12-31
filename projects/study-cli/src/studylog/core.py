"""Pure CSV processing, independent of the terminal."""

import csv


def summarize(stream, minimum: int = 0) -> list[tuple[str, int]]:
    """Aggregate per subject before applying the nonnegative inclusive threshold."""
    if type(minimum) is not int or minimum < 0:
        raise ValueError("حداقل باید عدد صحیح نامنفی باشد")
    reader = csv.DictReader(stream, strict=True)
    if reader.fieldnames != ["subject", "minutes"]:
        raise ValueError("ستون‌ها باید subject,minutes باشند")
    totals: dict[str, int] = {}
    for i, row in enumerate(reader, 2):
        name = (row.get("subject") or "").strip()
        raw = (row.get("minutes") or "").strip()
        if None in row or not name or not raw.isdecimal() or int(raw) == 0:
            raise ValueError(f"ردیف نامعتبر: {i}")
        totals[name] = totals.get(name, 0) + int(raw)
    selected = [(name, n) for name, n in totals.items() if n >= minimum]
    return sorted(selected, key=lambda pair: (-pair[1], pair[0]))
