"""Antigravity CLI (``agy``) for Harbor 0.28, under SWE-bench Pro V2's locked protocol.

Same as Harbor's built-in ``antigravity-cli`` agent, plus:

1. Patch capture and plan copy (``_locked.locked_run``), as for Claude Code.
2. ``oauth_token_file``: a host ``.tar.gz`` of agy's config folder after ``agy login``
   (``antigravity-cli/`` with the saved Google sign-in; ``evals/agy-login`` makes it). It is
   unpacked into ``~/.gemini`` before the run, so agy runs on the user's Antigravity
   subscription and needs no ``GEMINI_API_KEY``. The sign-in file alone is not enough.
   Harbor's agent only knows API keys, a gateway or Google Cloud credentials.

Skills come in with Harbor's ``--skill``, which copies real files into
``~/.gemini/antigravity-cli/skills`` (agy's ``read_file`` refuses links that lead outside its
allowed folders).
"""

from __future__ import annotations

import shlex
from pathlib import Path

from pydantic import Field

from harbor.agents.installed.antigravity_cli import AntigravityCli, AntigravityCliOptions
from harbor.environments.base import BaseEnvironment
from harbor.models.agent.context import AgentContext

from _locked import locked_run

_STAGING = "/runtime/agy-home.tar.gz"


class LockedAntigravityCliOptions(AntigravityCliOptions):
    oauth_token_file: str | None = Field(
        default=None,
        description="Host .tar.gz of agy's config folder after agy login, unpacked into ~/.gemini.",
    )


class LockedAntigravityCli(AntigravityCli):
    options_model = LockedAntigravityCliOptions
    options: LockedAntigravityCliOptions

    @staticmethod
    def name() -> str:
        return "antigravity-cli-locked-assflow"

    @classmethod
    def check_model_credentials(cls, connection, *, kwargs, env, explicit_env=None):
        if (kwargs or {}).get("oauth_token_file"):
            return  # signed in with a subscription: no API key needed
        super().check_model_credentials(
            connection, kwargs=kwargs, env=env, explicit_env=explicit_env
        )

    def _resolve_api_key(self) -> str:
        if self.options.oauth_token_file:
            return ""  # agy falls back to the saved sign-in
        return super()._resolve_api_key()

    async def _upload_token(self, environment: BaseEnvironment) -> None:
        src = Path(self.options.oauth_token_file or "").expanduser().resolve()
        if not src.is_file():
            raise ValueError(f"not a file: {src}")
        await environment.upload_file(src, _STAGING)
        if environment.default_user is not None:
            owner = shlex.quote(str(environment.default_user))
            await self.exec_as_root(environment, command=f"chown {owner} {_STAGING}")
        await self.exec_as_agent(
            environment,
            command=(
                f"mkdir -p ~/.gemini && tar xzf {_STAGING} -C ~/.gemini && "
                f"chmod -R go-rwx ~/.gemini/antigravity-cli && rm -f {_STAGING}"
            ),
        )

    async def run(
        self, instruction: str, environment: BaseEnvironment, context: AgentContext
    ) -> None:
        async def body() -> None:
            if self.options.oauth_token_file:
                await self._upload_token(environment)
            await super(LockedAntigravityCli, self).run(instruction, environment, context)

        await locked_run(self, environment, body)
