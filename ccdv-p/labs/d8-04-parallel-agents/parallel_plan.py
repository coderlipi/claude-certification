# Step 1: where a named worktree lives
def worktree(name):
    return ".claude/worktrees/" + name, "worktree-" + name
print(worktree("fix-login"))


# Step 2: .worktreeinclude copies a file only if it matches AND is gitignored
import fnmatch
patterns = [".env", ".env.local"]
files = {".env": True, ".env.local": True, "app.py": False}
copied = [f for f, ignored in files.items() if ignored and any(fnmatch.fnmatch(f, p) for p in patterns)]
print("copied:", copied)


# Step 3: a subagent file needs a name and a description
agent = "---\nname: reviewer\ndescription: Reviews diffs\ntools: Read, Grep\n---\nYou review code."
head = agent.split("---")[1]
keys = [line.split(":")[0] for line in head.strip().splitlines()]
print("missing:", [k for k in ("name", "description") if k not in keys])


# Step 4: two agents on the same file will collide
tasks = {"agent-a": {"login.py", "ui.py"}, "agent-b": {"login.py", "db.py"}}
print("collide on:", sorted(tasks["agent-a"] & tasks["agent-b"]))
