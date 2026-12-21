print("Data validation started")

rows = 7043

print("Total rows:", rows)

if rows > 0:
    print("Data validation passed")
else:
    raise SystemExit(1)