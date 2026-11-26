__all__ = [
    "Bot",
    "CheckFailure",
    "Cog",
    "CommandInvokeError",
    "Context",
    "ContextABC",
    "Intents",
    "Interaction",
    "Message",
    "command",
    "get_ext_path",
    "hybrid_command",
    "is_owner",
    "text_command",
    "when_mentioned_or",
]

import sys
from collections import deque
from collections.abc import Iterator
from functools import cache
from pathlib import Path

from discord import Intents
from discord import Interaction
from discord import Message
from discord.app_commands import command

from .bot import Bot
from .commands import CheckFailure
from .commands import Cog
from .commands import CommandInvokeError
from .commands import hybrid_command
from .commands import is_owner
from .commands import text_command
from .commands import when_mentioned_or
from .context import Context as ContextABC

type Context = ContextABC[Bot]


@cache
def get_ext_path():
    this_dir = Path(__file__).parent
    repo_root = this_dir.parent.parent
    extdir = (repo_root / "ext").resolve()
    assert extdir.is_dir()

    e = extdir.as_posix()
    if e not in sys.path:
        sys.path.append(e)

    return extdir


def get_plugins() -> Iterator[str]:
    dirs: deque[tuple[Path, str]] = deque([(get_ext_path() / "plugins", "plugins")])
    while dirs:
        dir, prefix = dirs.popleft()
        for path in dir.iterdir():
            if path.name.startswith((".", "_")):
                continue
            p_prefix = prefix + "." + path.name.rstrip(".py")
            if path.is_dir():
                dirs.append((path, p_prefix))
            elif path.is_file() and path.suffix.endswith(".py"):
                yield p_prefix
