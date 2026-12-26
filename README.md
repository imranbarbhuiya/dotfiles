# dotfiles

Personal shell, editor, terminal, Git, and development-tool configuration.

## Current macOS setup

- Zsh + Oh My Zsh for the terminal
- Homebrew Bash 5 for Claude Code's Bash tool
- Starship prompt
- Rex terminal
- Zed editor (AI features off)
- JetBrainsMono Nerd Font
- fnm for Node.js
- Bun
- Python 3 for shared skill commands
- Android Studio JBR + Android SDK
- OrbStack for Docker (memory capped at 8 GB)
- Homebrew `kubectl`
- 1Password CLI (`op`) for secrets
- Claude Code

## Files

| Path | Purpose |
| --- | --- |
| `shell/.shellenv` | PATH and exported variables shared by Zsh and Bash: Homebrew, fnm, Bun, Rust, Android, and Java |
| `shell/bun-pin` | Select a locally installed Bun version from a project's package manager field |
| `shell/agent-heavy` | Run one large verification job at a time across local agents |
| `zsh/` | Zsh startup files: Oh My Zsh, Starship, completions, and OrbStack |
| `bash/` | Bash startup files; they only load the shared environment |
| `git/global-ignore` | Global Git ignore patterns |
| `gh/config.yml` | GitHub CLI preferences without authentication |
| `Codex/` | Portable Codex settings |
| `.agents/AGENTS.md` | Exact local shared agent instructions |
| `starship.toml` | Starship prompt and Git status styling |
| `.gitconfig` | Global Git behavior, signing, aliases, rebase and diff defaults; no interactive editor, so agents commit and rebase without prompts |
| `.gitignore` | Local and sensitive state exclusions |
| `zed/settings.json` | Zed editor settings |
| `docker/local-dev/` | Shared local Postgres, Redis, MongoDB, RabbitMQ, and MinIO for every project |
| `t3code/` | T3 Code themes (Nightfall, Snowfall), their background images and the scripts that draw them |
| `Claude/` | Shared Claude Code defaults, global instructions, launchers, and skill sync/doctor commands |
| `PowerShell/` | Windows PowerShell setup |
| `Windows-Terminal/` | Windows Terminal configuration |
| `parbez-renovate.json` | Shared Renovate preset |

## macOS setup

Install the main tools:

```sh
brew install bash starship fnm bun python@3.14 kubernetes-cli 1password-cli
brew install --cask font-jetbrains-mono-nerd-font orbstack zed
```

Install Oh My Zsh and `zsh-autosuggestions`, then link or copy the configs to their expected locations:

```sh
ln -sf "$PWD/shell/.shellenv" "$HOME/.shellenv"
ln -sf "$PWD/zsh/.zshenv" "$HOME/.zshenv"
ln -sf "$PWD/zsh/.zshrc" "$HOME/.zshrc"
ln -sf "$PWD/zsh/.zprofile" "$HOME/.zprofile"
ln -sf "$PWD/bash/.bashrc" "$HOME/.bashrc"
ln -sf "$PWD/bash/.bash_profile" "$HOME/.bash_profile"
mkdir -p "$HOME/.config"
ln -sf "$PWD/starship.toml" "$HOME/.config/starship.toml"
ln -sf "$PWD/.gitconfig" "$HOME/.gitconfig"
```

Both shells get their PATH and exported variables from `~/.shellenv`, so a tool resolves to the
same binary in either. Add new PATH entries and exports there; keep prompt, completions and
other interactive setup in `.zshrc`.

### Local builds and Bun versions

Turbo, Vitest and Rayon default to two workers each. Explicit environment settings take precedence.
Noninteractive `zsh -c` commands load just these defaults and the Bun selector.
Use `agent-heavy <command> [args...]` for large foreground jobs. It waits for a per-user file lock
and passes through the command's exit status. Keep long-lived servers outside the queue.

Install the helpers before starting a new shell. The Bun selector needs `jq`.

```sh
pins="$HOME/.local/share/bun-pins"
mkdir -p "$pins/bin" "$HOME/.local/bin"
install -m 755 shell/agent-heavy "$HOME/.local/bin/agent-heavy"
install -m 755 shell/bun-pin "$pins/bin/bun"
ln -sf bun "$pins/bin/bunx"
```

To register a trusted Bun binary, set `binary` to its absolute path and run the following in the same shell.

```sh
version=$("$binary" --version)
mkdir -p "$pins/versions/$version"
install -m 755 "$binary" "$pins/versions/$version/bun"
ln -sf bun "$pins/versions/$version/bunx"
```

Both commands look for the nearest `packageManager` field up to the Git root. An exact
`bun@x.y.z` pin selects that registered version. Unregistered versions and unpinned projects
use the normal installation. The selector makes no downloads.

Restart the shell after changing Zsh configuration:

```sh
exec zsh
```

Starship reads `~/.config/starship.toml` when rendering the prompt, so Starship-only changes normally appear on the next prompt without restarting the shell.

## Docker and shared dev services

Docker runs on OrbStack, which returns memory to macOS when containers go idle. Cap it so it
stays clear of the Android emulator:

```sh
orb config set memory_mib 8192 && orb stop
```

`docker/local-dev/` is one shared instance of each backing service, so projects and worktrees
create a database, vhost, or bucket inside it instead of starting their own containers. Link it
to the path agents expect and start it:

```sh
mkdir -p ~/docker
ln -s "$PWD/docker/local-dev" ~/docker/local-dev
cd ~/docker/local-dev && docker compose up -d
```

Ports, credentials, and version pins are in `docker/local-dev/README.md`. The credentials are
local-only defaults and every port listens on `127.0.0.1`.

## Claude Code

The `Claude/` directory contains public-safe generic configuration only. Authentication, sessions, history, MCP state, and device-specific state are intentionally excluded.

The `clpersonal` and `clwork` executables select separate config directories and forward all Claude arguments without shell aliases. The shared settings use Concise output. `skills-sync` links `~/.agents/skills` into all local Claude profiles, and `skills-doctor` checks their links without changes. For setup details, see `Claude/README.md`.

## Notes

Secrets, authentication state, local agent state, sessions, databases, logs, sockets, caches, and `.env` files are intentionally excluded from the repository.

## Additional development configs

Git configuration includes
SSH signing through 1Password and rewrites GitHub HTTPS URLs to SSH; it
contains a public signing key, not private key material.

For the other configs, copy or link the matching paths after reviewing them:

| Repository path | Local destination |
| --- | --- |
| `zsh/.zshenv` | `~/.zshenv` |
| `git/global-ignore` | `~/.gitignore` |
| `gh/config.yml` | `~/.config/gh/config.yml` |
| `zed/settings.json` | `~/.config/zed/settings.json` |
| `Codex/config.toml` | Merge into `~/.codex/config.toml` |
| `.agents/AGENTS.md` | `~/.agents/AGENTS.md` |
| `Claude/CLAUDE.md` | Symlink to the shared instructions; see `Claude/README.md` |

This repository is a reviewed snapshot, not an automatic uploader. Review local
changes before committing them. Package-manager authentication files, SSH host
configs, private project permissions, app-managed paths, and conversation/runtime
state remain local. OpenCode custom-provider settings and service credentials,
package-manager auth-only files, and generated shell integrations are excluded.
Rex keeps its settings in app preferences, so there is no Rex config file to
copy. The existing Windows configs are retained.
