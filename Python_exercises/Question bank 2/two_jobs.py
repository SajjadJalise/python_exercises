# programe to clear which place to work or not.

n = str(input())

if n in ("shanbe", "doshanbe", "chaharshanbe"):  # noqa: SIM222
    print("perspolis")
elif n in ("yekshanbe", "seshanbe", "panjshanbe"):  # noqa: SIM222
    print("bahman")
else:
    print("tatil")