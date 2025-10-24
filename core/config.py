# core/config.py
from __future__ import annotations
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Any
import yaml

@dataclass
class ProjectContext:
    base_dir: Path
    # selections filled across pages
    selections: Dict[str, Any] = field(default_factory=dict)
    distro_meta: Dict[str, Any] = field(default_factory=dict)

    def distros_root(self) -> Path:
        return self.base_dir / "distros"

    def load_distro_yaml(self, distro_key: str) -> Dict[str, Any]:
        yml = self.distros_root() / distro_key / "distro.yaml"
        if not yml.exists():
            raise FileNotFoundError(f"Missing distro.yaml for '{distro_key}' at {yml}")
        with open(yml, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f) or {}
        self.distro_meta = data
        return data

    def save_build_yaml(self, out_path: Path) -> None:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            yaml.safe_dump(self.selections, f, allow_unicode=True, sort_keys=False)
