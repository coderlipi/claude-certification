# Step 1: the agent's environment holds no secrets
agent_env = {"PATH": "/usr/bin", "TICKET": "884"}
leaks = [name for name in agent_env if "KEY" in name or "TOKEN" in name]
print("secrets in agent env:", len(leaks))

# Step 2: the proxy, outside the agent, adds the key
REAL_KEY = "sk-test-not-real"
request = {"host": "api.example.com", "headers": {}}


def inject(req):
    return {**req, "headers": {"x-api-key": REAL_KEY}}


print("agent sends key:", "x-api-key" in request["headers"])
print("api receives key:", "x-api-key" in inject(request)["headers"])

# Step 3: never mount credential files into the sandbox
RISKY = [".env", ".git-credentials", ".aws/credentials"]
for path in [".env", "src/app.py"]:
    print("mount", path, "->", "blocked" if path in RISKY else "ok")

# Step 4: the proxy only talks to allowed hosts
ALLOWED = ["api.example.com"]
for host in ["api.example.com", "evil.example.net"]:
    print(host, "->", "allowed" if host in ALLOWED else "blocked")
