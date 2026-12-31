# Step 1: the action picks its mode from one input
def mode(inputs):
    return "automation" if inputs.get("prompt") else "interactive"
print(mode({"prompt": "Review this PR"}))
print(mode({}))


# Step 2: the permissions the example workflow grants
perms = {"contents": "read", "pull-requests": "write", "issues": "write", "actions": "read"}
needed = {"id-token": "write", "actions": "read"}
print("missing:", [k for k, v in needed.items() if perms.get(k) != v])


# Step 3: a key belongs in secrets, never in the file
good = "anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}"
bad = "anthropic_api_key: sk-ant-EXAMPLE"
print("hardcoded:", "secrets." not in good, "secrets." not in bad)


# Step 4: pushes made with the default token do not start more workflows
def starts_ci(token):
    return token != "default GITHUB_TOKEN"
print(starts_ci("default GITHUB_TOKEN"), starts_ci("GitHub App token"))
