# Quera Bank 2: Two jobs
# First written: 7 Dey 1405 (28 Dec 2026) | What it does: workplace by weekday.

n = str(input())

if n in ("shanbe", "doshanbe", "chaharshanbe"):  # noqa: SIM222
    print("perspolis")
elif n in ("yekshanbe", "seshanbe", "panjshanbe"):  # noqa: SIM222
    print("bahman")
else:
    print("tatil")
