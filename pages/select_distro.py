# pages/select_distro.py
from __future__ import annotations
from pathlib import Path
from PyQt6.QtWidgets import QWizardPage, QVBoxLayout, QLabel, QListWidget

from core.config import ProjectContext

class PageSelectDistro(QWizardPage):
    def __init__(self, ctx: ProjectContext):
        super().__init__()
        self.ctx = ctx
        self.setTitle("Select Distro Profile")
        self.setSubTitle("Choose a distro profile (reads distros/*/distro.yaml)")

        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Available distros:"))

        self.listw = QListWidget()
        layout.addWidget(self.listw)

    def initializePage(self) -> None:
        self.listw.clear()
        root = self.ctx.distros_root()
        if root.exists():
            for p in sorted(root.iterdir()):
                if (p / "distro.yaml").exists():
                    self.listw.addItem(p.name)

    def validatePage(self) -> bool:
        item = self.listw.currentItem()
        if not item:
            return False
        key = item.text()
        self.ctx.selections["distro"] = key
        self.ctx.load_distro_yaml(key)
        return True
