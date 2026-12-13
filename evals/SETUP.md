# Eval setup on a new machine

What you need to run `evals/run` on a fresh Mac or Linux box. Every version is pinned:
Harbor in `evals/pyproject.toml` and `evals/uv.lock`, everything else in `evals/pins.env`.

## 1. Tools

| Tool | Why | Install (macOS) |
|---|---|---|
| git, uv | clone, Python env for Harbor | `brew install git uv` |
| A Docker engine with Compose | Harbor starts each task in a container | `brew install colima docker docker-compose docker-buildx` |
| Rosetta 2 (Apple Silicon only) | the task images are linux/amd64 | `softwareupdate --install-rosetta --agree-to-license` |

Colima is open source and needs no account. Docker Desktop also works, but needs a paid
licence at larger companies. Point the Docker CLI at the Compose and buildx plugins once:

```bash
mkdir -p ~/.docker
# merge this key into ~/.docker/config.json if the file already exists
echo '{"cliPluginsExtraDirs":["/opt/homebrew/lib/docker/cli-plugins"]}' > ~/.docker/config.json
```

Start the engine. `--vz-rosetta` runs amd64 images through Rosetta, which is much faster than
QEMU. Give it room: one task image is 3–10 GB.

```bash
colima start --vm-type vz --vz-rosetta --arch aarch64 --cpu 6 --memory 14 --disk 200
docker info --format '{{.OperatingSystem}} {{.Architecture}}'   # Ubuntu ... aarch64
```

On Linux x86_64, install Docker Engine and the Compose plugin from your distribution. No
emulation is needed there.

## 2. Repo and Harbor

```bash
git clone https://github.com/AchuAshwath/assflow && cd assflow
uv sync --project evals --frozen        # installs harbor==0.28.0 from uv.lock
uv run --project evals --frozen harbor --version   # 0.28.0
```

Harbor sends usage telemetry by default. `evals/run` turns it off (`HARBOR_TELEMETRY=off`);
set the same variable when you call `harbor` by hand.

## 3. Sign-in token

The agent runs the real Claude Code CLI in each sandbox, signed in with your own subscription.

```bash
claude setup-token          # browser sign-in, prints a long-lived token
```

Put it in `evals/.env` (git ignores this file) and keep the file private:

```bash
umask 077; echo 'CLAUDE_CODE_OAUTH_TOKEN=<token>' > evals/.env
```

Unset `ANTHROPIC_API_KEY` in the shell that runs the eval, or the run would bill that key.
`evals/run` refuses to start while it is set.

**Cursor and Antigravity (optional).** Add a key for each harness this machine should run. The
suite runs the lines it has a key for and skips the rest, so one machine can run Claude and another
Cursor and Antigravity.

| Key in `evals/.env` | From | Bills |
|---|---|---|
| `CURSOR_API_KEY` | Cursor dashboard → Integrations → API keys | your Cursor plan's usage |
| `AGY_OAUTH_TOKEN_B64` | `evals/agy-login` (one Google sign-in) | your Antigravity subscription |
| `GEMINI_API_KEY` (instead of the line above) | Google AI Studio → API keys | that Google project |

A machine with little disk runs the easy tasks only: `evals/suite lite --set local` needs one
image of about 0.8 GB; each HARD-51 image is 3–5 GB.

## 4. Task set

`evals/run` takes a folder of Harbor tasks. For SWE-bench Pro HARD-51, fetch and check the
pinned copy with `evals/tasks/fetch`, then pass the folder it prints. Scale's re-grader
(`v2/tooling/patch_replay.py`) is found next to it, or set `SCALE_TOOLING`.

## 5. Check before any paid run

Free checks, no model calls:

```bash
# the reference patch passes and an empty patch fails, on one task
uv run --project evals --frozen harbor run -p <tasks> -i <task> -e docker -a oracle -o evals/jobs -y
uv run --project evals --frozen harbor run -p <tasks> -i <task> -e docker -a nop    -o evals/jobs -y
# the commands a real run would use
evals/run none <tasks> -i <task> --dry
```

## Apple Silicon: what emulation does to the numbers

The task images exist only for linux/amd64, so on an M-series Mac every command in the
sandbox runs under Rosetta. Tokens and cost do not change (the model runs on Anthropic's
side), and neither does the reward. Wall time does: tests, builds and installs inside the
container run slower than on x86, so the agent waits longer for every test run. Compare wall
times only between runs on the same machine and engine. Use a cloud sandbox (Modal, Daytona)
or an x86 Linux box when wall time must be comparable with published numbers.
