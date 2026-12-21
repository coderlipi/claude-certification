# Claude Code

**Exam weight: 8% (Domain 8)** · Facts checked against exam guide v1.1

Most of this domain comes down to one distinction: what is *advice* and what is *enforced*. A line in a markdown file is advice. A permission rule or a hook script is enforcement. Keep that in your head and a large share of the questions answer themselves.

Seven topics follow: project memory, skills, subagents, hooks, permissions, headless mode and CI. Then we wire them into a small code review bot.

## CLAUDE.md: the page you hand a new hire

Every Claude Code session starts with a fresh context window. On Monday you explain that tests run with pytest. On Tuesday you explain it again. The fix is the same as for a new hire: give them one page on day one. That page is `CLAUDE.md`, a plain markdown file Claude reads at the start of every session. Put in it what you would otherwise repeat: build and test commands, the project layout, and "always do this" rules.

It can live in four places:

- **Managed policy**, set by your company for everyone
- **User file**, in your home `.claude` folder, for all your projects
- **Project file**, `./CLAUDE.md`, shared with the team through Git
- **`CLAUDE.local.md`**, your private notes, kept out of Git

They do not override each other. Claude loads them together, so a rule in the user file and a rule in the project file are both in context.

A Support Desk version might be short:

```markdown
# Support Desk

## Commands
- Run tests: python -m pytest -q

## Rules
- Review only the diff, not the whole repo.
- Never read or print .env files.
```

Aim for under about 200 lines, and make every line checkable. "Run `python -m pytest -q`" is checkable; "test your changes" is not. You can pull in another file with an at sign (`@README.md`), and `/init` asks Claude to draft a first version.

Now the part the exam loves. `CLAUDE.md` is context, not a lock. Claude usually follows it, but nothing forces it to. If a rule must never be broken, such as "never read `.env` files", add a permission rule or a hook. What you wrote here is advice; the later sections are enforcement.

## Skills: the cookbook on the shelf

Say your `CLAUDE.md` has grown to four hundred lines because it holds every procedure. Claude follows long files less well, and every session pays for all of it. A skill fixes that. Think of a cookbook: you always see the spine labels, but you open a recipe only when you cook it. A skill's short description is always in context, so Claude knows it exists. Its full body loads only when the skill is used.

A skill is a folder with a `SKILL.md` file. Project skills live in `.claude/skills/<name>/`, personal ones in `~/.claude/skills/<name>/`. At the top, between lines of dashes, is the frontmatter. `name` is the command name and `description` says what the skill does and when to use it. Below it is the body, in plain steps. Extra files, like a checklist, can sit beside it and load only when needed.

You can start a skill by typing `/` and its name, or Claude can load it itself when your request matches the description, which is why the description deserves care. For a skill that must only run when you say so (deploy is the usual example), set `disable-model-invocation: true`; then Claude never loads it on its own, and its description is not even in context. The `allowed-tools` field lists tools the skill may use without asking.

Rule of thumb: facts that apply every session go in `CLAUDE.md`; multi-step procedures go in a skill. A classic question: a new session has just started and nobody has used the skill, so what is in context? Only its description.

## Subagents: the intern at the archive

You ask Claude to review a big diff. It opens thirty files, and your chat fills with file contents you never needed to see. Send an intern to the archive instead: they read the boxes and come back with a one-page summary, and your desk stays clear. A subagent runs in its own context window with its own instructions and tools. It does not see your chat history. Only its final summary comes back.

A subagent is a markdown file in `.claude/agents/`. `name` and `description` are required, and the description tells Claude when to hand work over ("use proactively" is how you invite that). `tools` is an allowlist, so a reviewer with only Read, Grep and Glob cannot edit anything. `disallowedTools` is the opposite, a denylist. `model` picks the model. Everything below the dashes is its system prompt.

It gets used when Claude matches your task to the description, when you ask by name ("use the code reviewer subagent"), or when you run the whole session as that agent with `claude --agent <name>`. The intern never saw your chat, so the task message has to carry everything it needs.

Exam shape: "a review prints thousands of lines of file contents, you want them out of the main chat, and the helper must not be able to edit files". A subagent with a tools allowlist. A skill would share your main context, and a second terminal window isolates nothing.

## Hooks: the guard at the door

You wrote "never read .env" in `CLAUDE.md`. Claude read it once anyway. That line was advice, and advice can be missed. A hook is a command that Claude Code itself runs at a fixed moment, so it does not depend on what the model decides. Think of a guard who checks every visitor whatever they say.

The moments are called events. The ones to know:

- `PreToolUse`: before a tool runs, and it can block it
- `PostToolUse`: after a tool ran, good for formatting or logging
- `UserPromptSubmit`: when you send a prompt
- `Stop`: when Claude finishes
- `SessionStart`: when a session begins

Hooks live in a settings file and have three levels: the event, a matcher group (the matcher names which tools it applies to; a pipe means "or"), and the list of handlers. A handler of type `command` runs a shell command, here a Python script. Use the project-dir variable so the path works from any folder.

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Read|Edit|Write|Bash",
        "hooks": [
          { "type": "command",
            "command": "python3 \"$CLAUDE_PROJECT_DIR/.claude/hooks/block_env.py\"" }
        ]
      }
    ]
  }
}
```

This is the shape used in the lab's `settings.json`.

How does the script talk to Claude Code? Claude Code sends one JSON object on standard input, holding the tool name and its input, such as the file path. The script answers with its **exit code**:

- **0**: no objection, the call goes on.
- **2**: block. The tool call stops, and what you print to standard error is shown to Claude as the reason.
- **anything else**, like 1: only a non-blocking error, and the call goes ahead.

That last row is where people get caught. A sloppy hook checks only the `Read` tool, so a bash command running `cat .env` sails through with exit 0. And when the script crashes, Python exits with code 1, which does not block. The safe pattern is to check every tool that can reach files, and to block when anything goes wrong (fail closed). The lab hook blocks even when it cannot read its own input.

Question shape: "the team needs a guarantee Claude never reads `.env`". A `PreToolUse` hook that exits with code 2. Louder advice is still advice, a skill is instructions rather than enforcement, and `--bare` mode skips hooks, so nothing would block.

## Permissions: three lists and a mode

If Claude asks about every command, you click yes fifty times. If you allow everything, you worry. The middle path is three rule lists in `settings.json`: `allow`, `ask` and `deny`.

A rule is a tool name, or a tool name with a pattern in brackets: `Bash(npm run *)` matches any npm run command, `Read(./.env)` matches one file. Order matters. Claude Code checks **deny first, then ask, then allow, and the first match wins.** So an allow rule can never carve an exception out of a deny rule. If settings allow `Bash(git *)` and deny `Bash(git push *)`, then `git push origin main` is blocked.

Separately, the **permission mode** sets the baseline for whatever your rules do not cover:

| Mode | In plain words |
|---|---|
| default | asks before most edits and commands |
| acceptEdits | approves file edits for you |
| plan | explore and plan, change nothing |
| auto | a background classifier decides instead of you |
| dontAsk | denies anything that would need a prompt; good for locked-down automation |
| bypassPermissions | skips almost every prompt; only in an isolated container or VM |

Permission rules are enforced by Claude Code, not by the model, and a sentence in `CLAUDE.md` cannot change them. They have limits: a deny rule on one command form does not cover every other way of running the same thing. For a hard guarantee, combine a deny rule with a hook, as the lab does.

## Headless mode: the drive-through

Interactive Claude Code is a conversation at a table. Headless mode is a drive-through: one order in, one answer out. Add `-p` to the command. Claude Code runs your prompt, prints the result and exits, with a zero exit code on success. It also reads standard input, so you can pipe a diff or a log straight in.

Output formats:

- **text** (default): plain text
- **json**: one object with the answer in a field called `result`, plus the session id and cost details
- **stream-json**: one JSON event per line while Claude works, for live progress

In scripts use JSON and read `result` with `jq`. To force a particular shape, add `--json-schema` and read the `structured_output` field instead.

Nobody can click yes in a script, so say in advance what is allowed. `--allowedTools` pre-approves tools like Read and Grep, and in `-p` mode a call that needs approval with no rule is denied. `--permission-mode dontAsk` denies everything not pre-approved, which suits CI. `--max-turns` stops a runaway job. And `--bare` skips your hooks, `CLAUDE.md` and subagents so scripts start faster. Use it when you do not need them. Our review bot needs all three, so it does not use `--bare`.

## CI: a colleague who never sleeps

A robot reviewer never gets tired, as long as you never hand it the master key. The simplest route is the GitHub Action `claude-code-action`. `/install-github-app` sets it up, or you copy a workflow file by hand. The workflow runs on pull request events, the `prompt` says what to do, and `claude_args` passes any command-line flag, like `--max-turns`.

The action has two modes. With no prompt, it waits for someone to mention `@claude` in a comment. With a prompt, it runs by itself on the event, which is what a review bot wants. It only runs for people with write access, and ignores bots unless you allow them. Any other CI system works too: install Claude Code, set the key from a secret in the environment, run `claude -p`.

Secrets are the heart of this topic:

- never put an API key in code, in a workflow file, or in a log
- store it as a repository secret and read it with the `secrets` expression
- on public repositories GitHub withholds secrets from fork pull requests, so a review that needs the key runs only for branches in your own repository
- to avoid a long-lived key altogether, the action can use identity federation
- cap cost with max turns and a job timeout

Where should the workflow's API key live? A repository secret. A workflow file is readable by anyone who can read the repository, `CLAUDE.md` is committed and read into context, and a pull request description is public text anyone can copy.

## Putting it together: the review bot

Lab 8 builds five files, and it is a good way to see the pieces cooperate.

1. `CLAUDE.md`: the commands and review rules. Review only the diff, report each problem as file, line, problem, fix, and never read or print `.env` files (advice, to be enforced next).
2. `.claude/agents/code-reviewer.md`: the description says to use it for diffs; tools are Read, Grep and Glob, so it can look but never edit; the body asks for at most five problems in a fixed format, or "No problems found.", because the script looks for that phrase.
3. `.claude/hooks/block_env.py`: reads the JSON from stdin and blocks if it cannot; recognises secret `.env` files (`.env.example` is allowed); inspects every tool that can reach a file, including every word of a bash command; prints the reason to stderr and exits 2 on a match.
4. `.claude/settings.json`: allow Read, Grep and Glob; deny Edit, Write and `git push`; register the hook on PreToolUse. Two layers: rules Claude Code enforces, and a hook that looks inside each call.
5. `review.sh` / `review.ps1`: makes the diff and pipes it into `claude -p`, with read-only allowed tools, `dontAsk` mode, eight max turns and JSON output, and no `--bare`. It prints `result` and exits 1 if problems were found, which fails the build.

You need no model key to test the hook. The lab's test script feeds it fake tool calls: reading source gives 0, reading `.env` gives 2, `.env.example` gives 0, `cat .env` in bash gives 2, broken input gives 2.

## What the exam tends to ask

- Where do shared project facts go? `CLAUDE.md`, committed to Git. Multi-step procedures go in a skill.
- What is in context at session start for a skill nobody has used? Only the description.
- A big review's output must stay out of the main chat, and the helper must not edit: a subagent with a tools allowlist.
- A guarantee, not a hope: a `PreToolUse` hook with exit code 2, plus deny rules.
- Allow `git *`, deny `git push *`, then `git push`: blocked, deny wins.
- A CI script needs the answer and the cost: `claude -p` with JSON output.
- No one to click yes: pre-approve with `--allowedTools` and use don't-ask mode.

## Try it

[Lab 8](../labs/lab8/README.md) builds the review bot. Run the hook test script first; it needs no key. Then run the review script on the sample diff, and finally think about how the same job would run in GitHub Actions with the key stored as a repository secret.

## Check yourself

1. Why is "never edit files under `payments/`" in `CLAUDE.md` not enough if you need a guarantee, and what are two things you could add?
2. Your hook script crashes with a Python traceback. Does Claude Code block the tool call? What should you change?
3. A teammate runs `claude -p "review this" --bare` in CI and is surprised the `.env` protection stopped working. Why?

<details>
<summary>Answers</summary>

1. `CLAUDE.md` is context Claude usually follows, not a lock. Add a deny rule for Edit and Write on that path, and a `PreToolUse` hook that exits with code 2 for anything touching it (one that looks at Bash too).
2. No. A crash exits with code 1, which is a non-blocking error, so the call goes ahead. Make the hook fail closed: catch errors and exit 2.
3. `--bare` skips hooks, `CLAUDE.md` and subagents, so the hook never ran. Drop `--bare` when you rely on them.

</details>

---

Previous: [07 Security and safety](07-security-and-safety.md) · Next: [09 How to answer exam questions](09-how-to-answer-exam-questions.md)
