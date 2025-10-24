# core/builder.py
from __future__ import annotations
from pathlib import Path
from typing import Tuple
from datetime import datetime

from .config import ProjectContext

class BuildRunner:
    def __init__(self, ctx: ProjectContext):
        self.ctx = ctx

    def run(self) -> Tuple[bool, str]:
        # Minimal MVP: just export selections → build.yaml and simulate build
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        out_dir = self.ctx.base_dir / "_builds" / stamp
        build_yaml = out_dir / "build.yaml"
        self.ctx.save_build_yaml(build_yaml)

        # Here you'd call actual shell steps (pacstrap, mksquashfs, xorriso...)
        # For MVP we simulate success.
        iso_name = self.ctx.selections.get("iso_name", "pdt-arch") + ".iso"
        iso_path = out_dir / iso_name
        iso_path.parent.mkdir(parents=True, exist_ok=True)
        iso_path.touch()  # simulate ISO output

        return True, f"Build completed.\nConfig: {build_yaml}\nISO: {iso_path}"
