entry = "Dan, we stayed in because your landlord still has the spare you called 'basically paid for' in March — knock on his door and explain the rent first."
print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
