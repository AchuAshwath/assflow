"""The locked-protocol steps every eval agent shares (Claude Code, Cursor CLI, Antigravity CLI).

1. Before the run: record the task's base commit in ``/logs/agent/base_sha``.
2. After the run, even when it fails: write the whole change since that commit (commits, staged,
   unstaged and new files) to ``/logs/agent/model.patch``. Scale's
   ``patch_replay:PatchReplayAgent`` applies it to a fresh image and runs the verifier there.
3. Copy plan folders (assflow's ``.prep/``, which git excludes) to ``/logs/agent/prep`` for
   ``evals/invocation``.
"""

from __future__ import annotations

import shlex
from collections.abc import Awaitable, Callable
from pathlib import Path

from harbor.environments.base import BaseEnvironment

_REPO = (
    'repo=$(git -C /app rev-parse --show-toplevel 2>/dev/null '
    '|| git -C /testbed rev-parse --show-toplevel 2>/dev/null || echo /app); cd "$repo"'
)
_RECORD_BASE = (
    f"mkdir -p /logs/agent; {_REPO} && git rev-parse HEAD > /logs/agent/base_sha"
)
# The same commands run again in the fresh sandbox by patch_replay, so the
# patch must apply to the base commit: diff the index against base_sha.
_CAPTURE = (
    f"{_REPO} && base=$(cat /logs/agent/base_sha 2>/dev/null || git rev-parse HEAD) && "
    "git add -A 2>/dev/null; git diff --cached --binary \"$base\" > /logs/agent/model.patch 2>/dev/null; "
    "git reset -q 2>/dev/null; wc -c < /logs/agent/model.patch; true"
)
_COPY_PLANS = (
    f"{_REPO} && mkdir -p /logs/agent/prep && "
    "for d in \"$repo/.prep\" /root/.prep /tmp/.prep \"$HOME/.prep\"; do "
    "[ -d \"$d\" ] && cp -r \"$d/.\" /logs/agent/prep/; done; true"
)


async def locked_run(
    agent, environment: BaseEnvironment, body: Callable[[], Awaitable[None]]
) -> None:
    """Record the base commit, run ``body``, then always capture the patch and plans."""
    await environment.exec(command=_RECORD_BASE, user="root", timeout_sec=120)
    try:
        await body()
    finally:
        try:
            result = await environment.exec(command=_CAPTURE, user="root", timeout_sec=300)
            await environment.exec(command=_COPY_PLANS, user="root", timeout_sec=120)
            agent.logger.info(f"model.patch bytes: {(result.stdout or '').strip()}")
        except Exception as exc:  # never hide the trial's own outcome
            agent.logger.warning(f"patch capture failed: {exc}")


async def upload_home(
    agent, environment: BaseEnvironment, host_dir: str | None, target: str
) -> None:
    """Copy a host folder's contents into ``target`` (for example ``~/.cursor``) as the agent user."""
    if not host_dir:
        return
    src = Path(host_dir).expanduser().resolve()
    if not src.is_dir():
        raise ValueError(f"not a folder: {src}")
    staging = f"/runtime/home-{src.name}"
    await environment.upload_dir(src, staging)
    if environment.default_user is not None:
        owner = shlex.quote(str(environment.default_user))
        await agent.exec_as_root(environment, command=f"chown -R {owner} {staging}")
    await agent.exec_as_agent(
        environment, command=f"mkdir -p {target} && cp -r {staging}/. {target}/"
    )
