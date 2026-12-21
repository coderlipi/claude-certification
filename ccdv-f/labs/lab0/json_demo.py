import json

good = '{"status": "shipped", "date": "2026-12-20"}'
bad = "Sure! Your order shipped on December 20."

print("good ->", json.loads(good))
print("bad  ->")
print(json.loads(bad))
