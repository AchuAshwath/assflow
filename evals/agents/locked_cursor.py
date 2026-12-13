"""Cursor CLI for Harbor 0.28, under SWE-bench Pro V2's locked protocol.

Same as Harbor's built-in ``cursor-cli`` agent, plus:

1. Patch capture and plan copy (``_locked.locked_run``), as for Claude Code.
2. ``cursor_home``: a host folder whose contents are copied into ``~/.cursor`` before the run
   (pstack's ``agents/`` and its ``rules/pstack-models.mdc``). Harbor's ``--skill`` copies
   skills only.
"""

from __future__ import annotations

from pydantic import Field

from harbor.agents.installed.cursor_cli import CursorCli, CursorCliOptions
from harbor.environments.base import BaseEnvironment
from harbor.models.agent.context import AgentContext

from _locked import locked_run, upload_home


class LockedCursorCliOptions(CursorCliOptions):
    cursor_home: str | None = Field(
        default=None, description="Host folder copied into ~/.cursor before the run."
    )


class LockedCursorCli(CursorCli):
    options_model = LockedCursorCliOptions
    options: LockedCursorCliOptions

    @staticmethod
    def name() -> str:
        return "cursor-cli-locked-assflow"

    async def run(
        self, instruction: str, environment: BaseEnvironment, context: AgentContext
    ) -> None:
        async def body() -> None:
            await upload_home(self, environment, self.options.cursor_home, "~/.cursor")
            await super(LockedCursorCli, self).run(instruction, environment, context)

        await locked_run(self, environment, body)
