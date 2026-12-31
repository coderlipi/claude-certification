# Step 1: documents carry a status and who may see them; filter before you search
DOCS = [
    {"title": "Refund policy v6", "text": "Refunds are allowed within 30 days.", "retired": True, "role": "agent"},
    {"title": "Refund policy v7", "text": "Refunds are allowed within 45 days.", "retired": False, "role": "agent"},
    {"title": "Salary bands", "text": "Refund staff salary bands are private.", "retired": False, "role": "hr"},
]


def retrieve(question, role):
    words = set(question.lower().split())
    found = []
    for d in DOCS:
        if d["retired"] or d["role"] != role:
            continue
        score = len(words & set(d["text"].lower().split()))
        if score:
            found.append((score, d["title"]))
    return [title for score, title in sorted(found, reverse=True)]


print(retrieve("is a refund allowed after 45 days", "agent"))
print(retrieve("refund staff salary bands", "agent"))


# Step 2: a citation points at exact characters in the source
def cite(doc, phrase):
    start = doc["text"].index(phrase)
    return {"cited_text": phrase, "start": start, "end": start + len(phrase)}


c = cite(DOCS[1], "45 days")
print(c["start"], c["end"])


# Step 3: verify the citation against your own copy of the source
def verify(c, doc):
    return doc["text"][c["start"]:c["end"]] == c["cited_text"]


print("cited ok:", verify(c, DOCS[1]))
print("bad cite ok:", verify(dict(c, cited_text="60 days"), DOCS[1]))


# Step 4: no source means say so, instead of guessing
def answer(question, role):
    found = retrieve(question, role)
    if not found:
        return "I don't know: no source"
    return "From " + found[0]


print(answer("is a refund allowed after 45 days", "agent"))
print(answer("what is the weather", "agent"))
