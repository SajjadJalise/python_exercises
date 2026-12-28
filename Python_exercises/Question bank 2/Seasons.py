# program to check the season by month in Australia.

n = str(input())

if n in ("september", "october", "november"):
    print("spring")
elif n in ("secember", "january", "february"):
    print("summer")
elif n in ("march", "april", "may"):
    print("autumn")
else:
    print("winter")
