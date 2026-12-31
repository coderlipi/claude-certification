# Step 1: the Bash sandbox covers commands, not the tools Claude Code runs itself
INSIDE = ["Bash", "PowerShell", "Monitor"]
for thing in ["Bash", "Read", "command hook"]:
    print(thing, "->", "inside the sandbox" if thing in INSIDE else "outside the sandbox")

# Step 2: a hardened container is a list of closed doors
FLAGS = {"--network none": "no network", "--read-only": "root is read-only",
         "--cap-drop ALL": "no extra powers", "--user 1000:1000": "not root"}
print("container doors closed:", len(FLAGS))

# Step 3: who owns the kernel?
KERNEL = {"container": "shared with the host", "VM": "its own"}
for layer, kernel in KERNEL.items():
    print(layer, "kernel:", kernel)


# Step 4: pick the layer for the job
def pick(untrusted_code):
    return "container or VM, no network" if untrusted_code else "sandbox plus permission rules"


print("run user code:", pick(True))
print("run own scripts:", pick(False))
