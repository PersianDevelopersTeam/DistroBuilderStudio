# core/utils.py
from __future__ import annotations
from shutil import which
from typing import Iterable

REQUIRED_TOOLS = [
    "pacstrap",  # Arch-based base install
    "mksquashfs",  # squashfs-tools
    "xorriso",  # ISO creator (grub-mkrescue/xorriso pipeline)
]

OPTIONAL_TOOLS = [
    "rsync",
    "grub-mkstandalone",
]

def find_missing_tools(tools: Iterable[str]) -> list[str]:
    return [t for t in tools if which(t) is None]
