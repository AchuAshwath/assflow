"""Claude Code for Harbor 0.28, under SWE-bench Pro V2's locked protocol.

Same as Harbor's built-in ``claude-code`` agent, plus three things:

1. Patch capture. After the run, the whole change since the task's base commit
   (commits, staged, unstaged and new files) is written to
   ``/logs/agent/model.patch``. Scale's ``patch_replay:PatchReplayAgent`` then
   applies it to a fresh image and runs the verifier there. Scale's own
   ``locked_claude_code`` diffs against HEAD, which loses work an agent
   commits (assflow's send-it commits on a branch), and it calls a Harbor 0.22
   method that 0.28 no longer has.
2. ``plugin_dirs``: comma-separated host folders, each a Claude Code plugin.
   Each is uploaded to ``/runtime/plugins/<name>`` and passed with
   ``--plugin-dir``. Harbor's ``--skill`` copies skills only, so a plugin's
   agents and docs (pstack's ``poteto-agent``) need this.
3. ``claude_home``: a host folder whose contents are copied into the session's
   ``$CLAUDE_CONFIG_DIR`` (for example ``rules/pstack-models.md``).
"""

from __future__ import annotations

import shlex
from pathlib import Path

from pydantic import Field

from harbor.agents.installed.claude_code import ClaudeCode, ClaudeCodeOptions
from harbor.environments.base import BaseEnvironment
from harbor.models.agent.context import AgentContext

_PLUGIN_ROOT = "/runtime/plugins"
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
# Plan folders (assflow's .prep/) are git-excluded, so the patch misses them: copy them out
# for evals/invocation to read the receipts.
_COPY_PLANS = (
    f"{_REPO} && mkdir -p /logs/agent/prep && "
    "for d in \"$repo/.prep\" /root/.prep /tmp/.prep; do [ -d \"$d\" ] && cp -r \"$d/.\" /logs/agent/prep/; done; true"
)


class LockedClaudeCodeOptions(ClaudeCodeOptions):
    plugin_dirs: str | None = Field(
        default=None,
        description="Comma-separated host folders, each a Claude Code plugin (--plugin-dir).",
    )
    claude_home: str | None = Field(
        default=None,
        description="Host folder copied into the session's $CLAUDE_CONFIG_DIR.",
    )


class LockedClaudeCode(ClaudeCode):
    options_model = LockedClaudeCodeOptions
    options: LockedClaudeCodeOptions

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._plugin_dirs = [
            Path(p).expanduser().resolve()
            for p in (self.options.plugin_dirs or "").split(",")
            if p.strip()
        ]
        home = self.options.claude_home
        self._claude_home = Path(home).expanduser().resolve() if home else None
        for path in [*self._plugin_dirs, *([self._claude_home] if self._claude_home else [])]:
            if not path.is_dir():
                raise ValueError(f"not a folder: {path}")

    @staticmethod
    def name() -> str:
        return "claude-code-locked-assflow"

    def build_cli_flags(self) -> str:
        flags = super().build_cli_flags()
        extra = " ".join(
            f"--plugin-dir {shlex.quote(f'{_PLUGIN_ROOT}/{p.name}')}"
            for p in self._plugin_dirs
        )
        return " ".join(x for x in (flags, extra) if x)

    async def _upload_extras(self, environment: BaseEnvironment) -> None:
        for plugin in self._plugin_dirs:
            await environment.upload_dir(plugin, f"{_PLUGIN_ROOT}/{plugin.name}")
        if self._claude_home is not None:
            config_dir = (self.environment_logs_dir / "sessions").as_posix()
            await environment.upload_dir(self._claude_home, config_dir)
        if environment.default_user is not None and (
            self._plugin_dirs or self._claude_home
        ):
            owner = shlex.quote(str(environment.default_user))
            await self.exec_as_root(
                environment,
                command=(
                    f"chown -R {owner} {_PLUGIN_ROOT} "
                    f"{shlex.quote(self.environment_logs_dir.as_posix())} 2>/dev/null || true"
                ),
            )

    async def run(
        self, instruction: str, environment: BaseEnvironment, context: AgentContext
    ) -> None:
        await environment.exec(command=_RECORD_BASE, user="root", timeout_sec=120)
        await self._upload_extras(environment)
        try:
            await super().run(instruction, environment, context)
        finally:
            try:
                result = await environment.exec(
                    command=_CAPTURE, user="root", timeout_sec=300
                )
                await environment.exec(command=_COPY_PLANS, user="root", timeout_sec=120)
                self.logger.info(
                    f"model.patch bytes: {(result.stdout or '').strip()}"
                )
            except Exception as exc:  # never hide the trial's own outcome
                self.logger.warning(f"patch capture failed: {exc}")
