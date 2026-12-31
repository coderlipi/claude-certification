import json

# Step 1: a feature list and a notes file, shared by every night
FEATURES = [{"name": "login", "passes": False},
            {"name": "search", "passes": False},
            {"name": "export", "passes": False}]
NOTES = []


# Step 2: one night: read the list, do one feature, test it, leave a note
def test(name, night):
    return not (name == "export" and night == 3)


def night(n):
    todo = [f for f in FEATURES if not f["passes"]]
    if not todo:
        NOTES.append(f"night {n}: nothing left")
    else:
        f = todo[0]
        f["passes"] = test(f["name"], n)
        NOTES.append(f"night {n}: {f['name']} " + ("passes" if f["passes"] else "FAILS"))
    print(NOTES[-1])


# Step 3: five nights in a row, nobody remembers anything
for n in range(1, 6):
    night(n)

# Step 4: the handover: passing count and one record as JSON
print(sum(f["passes"] for f in FEATURES), "of", len(FEATURES), "pass")
print(json.dumps(FEATURES[0]))
