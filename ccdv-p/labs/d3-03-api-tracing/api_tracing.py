# Step 1: check a destination before you add it
def check(dest):
    problems = []
    url = dest["endpoint_url"]
    host, _, port = url.split("//")[1].split("/")[0].partition(":")
    if not url.startswith("https://"):
        problems.append("needs https")
    if host.replace(".", "").isdigit():
        problems.append("hostname, not an IP")
    if port not in ("", "443"):
        problems.append("port 443 only")
    if url.endswith("/v1/traces"):
        problems.append("do not add /v1/traces")
    return problems or ["ok"]


print("good:", check({"endpoint_url": "https://otel.example.com"}))
print("bad:", len(check({"endpoint_url": "http://10.0.0.5:4318/v1/traces"})), "problems")


# Step 2: metadata only is the default, so prompts stay out of the span
SPAN = {"model": "model-a", "tokens": 120, "gen_ai.input.messages": "customer text"}


def export(span, mode="metadata_only"):
    if mode == "content":
        return dict(span)
    return {k: v for k, v in span.items() if k != "gen_ai.input.messages"}


print(sorted(export(SPAN)))
print(sorted(export(SPAN, "content")))


# Step 3: delivery is at least once, so the same span can arrive twice
RECEIVED = [("t1", "s1"), ("t1", "s2"), ("t1", "s1")]
print("received:", len(RECEIVED), "unique:", len(set(RECEIVED)))


# Step 4: the sampled flag in traceparent decides if the API emits a span
def emitted(traceparent):
    return traceparent.split("-")[3] == "01"


print("sampled:", emitted("00-" + "a" * 32 + "-" + "b" * 16 + "-01"))
print("not sampled:", emitted("00-" + "a" * 32 + "-" + "b" * 16 + "-00"))
