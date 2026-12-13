"""Antigravity CLI (``agy``) for Harbor 0.28, under SWE-bench Pro V2's locked protocol.

Same as Harbor's built-in ``antigravity-cli`` agent, plus patch capture and plan copy
(``_locked.locked_run``), as for Claude Code. Skills come in with Harbor's ``--skill``, which
copies real files into ``~/.gemini/antigravity-cli/skills`` (agy's ``read_file`` refuses links
that lead outside its allowed folders).
"""

from __future__ import annotations

from harbor.agents.installed.antigravity_cli import AntigravityCli
from harbor.environments.base import BaseEnvironment
from harbor.models.agent.context import AgentContext

from _locked import locked_run


class LockedAntigravityCli(AntigravityCli):
    @staticmethod
    def name() -> str:
        return "antigravity-cli-locked-assflow"

    async def run(
        self, instruction: str, environment: BaseEnvironment, context: AgentContext
    ) -> None:
        async def body() -> None:
            await super(LockedAntigravityCli, self).run(instruction, environment, context)

        await locked_run(self, environment, body)
