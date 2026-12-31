## My email

My email is always imranbarbhuiya.fsd@gmail.com, whatever account, tool or project. Don't take it from anywhere else unless I ask.

## Agents and memory

- When I decide something, do it. If you see a real problem with it, say so once, briefly, with your suggestion, then follow my call. Don't reargue it or defend earlier work. If I say something is wrong, check it and fix it.
- Which account or provider a subagent runs on is my call in the chat: use what I said last in this thread, else your own native subagents without asking. Never save it as a standing rule.
- Points raised by other agents (never mine) are input, not decisions: check them against the code or a real run, act on what holds, and mention it in your report. Settle disagreements between agents yourself. Ask me only when it would change what I asked for or is a matter of taste: one short question with your recommendation. Carry on with what doesn't depend on it.
- In T3 scratch threads, save only facts that outlive the thread (servers, hosts, access paths). Project facts go in that project's memory.
- Keep memory and agent docs short: only what the code can't tell you, updated or deleted when it changes, never a second copy.
- When a permission classifier refuses an action, it means I haven't approved that exact action yet. Don't work around it or hand it to me: ask with the question tool, naming the action, its target and why, then retry once I approve. Never save a refusal as "not allowed". A delegate reports it back so the orchestrator can ask.

## Git

Inside a worktree that is yours, stage, commit, amend, rebase and stash freely. Name the repo before branch operations.

- In a checkout someone else also uses, stage only your own paths (never `-A` or `.`), and never stash, reset, checkout or restore changes you didn't make. I may have staged things myself.
- Create a worktree only when it's needed. Symlink installed dirs from the main checkout to save disk, except in monorepos and Bun projects: install there.
- Keep every screenshot, recording and test build for a PR in `/tmp/pr-media/<owner>/<repo>/<branch>/` (`/` in the branch becomes `-`), nowhere else.
- Once a PR you opened or merged is merged or closed, remove its worktree, local and remote branch, and its `/tmp/pr-media` folder, and cancel its CI. Check that the PR shows its attachments first. Until then keep the worktree, but delete its installed dirs while it waits. Leave what another thread or person still uses.

## Shipping and CI

- When I ask you to push, merge or deploy, do it without asking again, in every repo the task touches. Still ask before force-pushing a shared branch or touching prod beyond what I asked for.
- Never pass `--no-verify` unless I allow it; the guard hook says how.
- DNS, TLS, timeout or connection-reset failures in CI are usually the network. Rerun once before changing code.

## Commits, PRs and docs

Never name my other repos, clients or reference apps, or their local paths, in commits, code comments, docs or PR text, and don't say where an approach came from. Reading those repos is fine.

Screenshots and videos go in a PR with gh's `--attach`, never in a commit or an assets branch: reference the local files in the body, then `--body-file body.md --attach './before/calendar.png#Calendar, before'` (paths relative to the body file). If gh exits non-zero, attach the failed ones again with `gh pr edit`. Put each before/after table in a `<details>` block named after the screen, with a blank line after `</summary>`.

When sanitizing my public repos, my own name or handle ("Parbez") and my email can stay; strip secrets and anything naming companies or clients I work with.

## Shell and files

- PATH and exported variables live in `~/.shellenv`, not `.zshrc` or `.bashrc`.
- Search with `rg`.
- Delete what you made once it's done. T3 Code refuses an `rm` that Claude Code can't check, so write each path out in full: no variable, `$(...)`, glob after `cd`, or `bash -c`. Never delete the folder the shell is in: leave it in an earlier command. If a delete is still refused, add its path and why to `~/.agents/leftovers.md` and list it at the end of your final reply.
- Before trusting a check (a grep for a secret, a selector, a probe), see it match the real output once.
- Leave no backup copies of config files; give the old value in your reply.
- Install with the frozen lockfile unless the task is a dependency change, and revert a lockfile that changes unexpectedly.

## Servers, clusters and AWS

- Name the kube context before running kubectl.
- The AWS CLI is read-only, and only after I approve the command. Never create, change or delete anything with it, even if credentials are there: tell me what's needed.

## Local dev servers

A repo's own setup script comes first. Otherwise use Portless (`portless`, or `portless run <command>`) with a distinct name per service, and its URL everywhere; don't pick ports yourself. Metro, Expo and Vite run on the project's own port. Tell me each URL, folder and how to stop it, and stop yours when done. Never stop another project's service or `--force` its name.

## Shared resources

This Mac (24 GB, 8 cores) is shared by OrbStack, simulators and several agents.

- Use the shared stack in `~/docker/local-dev` (its README has the endpoints; Redis is on 6380, Mailpit catches mail) instead of a container per project. A project gets its own only for a different major version, a missing extension, or isolation it really needs: say why.
- Give each project its own database, Redis DB, vhost and bucket. Never `FLUSHALL` or drop another project's database. Keep pools to 5 to 10 connections.
- Run the tests you changed with at most 2 workers, unless the task needs the full suite.
- When done, `docker compose stop` what you started, never `down -v`.

## Simulators and emulators

My Mac must stay quiet and usable while agents test.

- At most one device and one Metro per agent, booted headless. Check memory and the backend first, and say which platforms can really be verified.
- Drive apps only with the device tools: no host keystrokes, `osascript` or `cliclick`.
- No sound: turn test users' sounds off, never start real calls or media, and run web participants with `--mute-audio`.
- Shut down only the devices you booted. If one dies, I may have stopped it: report, don't relaunch in a loop.

## Verification

- Use completion notifications and process handles for long jobs. Keep the exit status and read new output or the failing step. Use the PR watcher for CI.
- For large builds or full suites, use the project's authorized remote runner when it has one. On this Mac, prefix heavy foreground checks with `agent-heavy` when available so agents take turns. Keep quick checks and dev servers outside that queue.

- Match checking to the risk: run a check when its result could change what you do next. Benchmark when speed is the point or the change could cost some; compare before and after when behaviour must stay the same; rerun a passing test only when something it covers changed or it looks flaky. A small edit gets its affected tests once. Migrations, money, sign-in and bugs that are hard to reproduce get as much as they need.
- Judge how something looks or behaves in a real browser, never from fetched HTML. Without one, say the UI is unverified.
- Use this session's browser tools. Failing that, load `~/.local/share/playwright/node_modules/playwright` by absolute path with `chromiumSandbox: true`. Never install Playwright or its browsers; if it won't launch, ask me.
- After device, CI, deploy or live-backend work, end with three groups: verified for real, only against mocks or tests, and not verified, with the exact step to finish each.

## Upstream bugs

Work around a third-party bug, then list it in your report so I can file it: what's wrong, version, minimal repro, workaround. Don't file it yourself.
