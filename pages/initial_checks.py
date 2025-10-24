# pages/initial_checks.py
from __future__ import annotations
from PyQt6.QtWidgets import QWizardPage, QVBoxLayout, QLabel, QTextEdit

from core.config import ProjectContext
from core.utils import REQUIRED_TOOLS, OPTIONAL_TOOLS, find_missing_tools

class PageInitialChecks(QWizardPage):
    def __init__(self, ctx: ProjectContext):
        super().__init__()
        self.ctx = ctx
        self.setTitle("Initial Checks")
        self.setSubTitle("Environment, tools, and prerequisites")

        layout = QVBoxLayout(self)
        self.report = QTextEdit()
        self.report.setReadOnly(True)
        layout.addWidget(self.report)

    def initializePage(self) -> None:
        missing_req = find_missing_tools(REQUIRED_TOOLS)
        missing_opt = find_missing_tools(OPTIONAL_TOOLS)
        lines = ["== PDT Studio Checks ==\n"]
        lines.append(f"Required tools: {REQUIRED_TOOLS}")
        lines.append(f"Missing required: {missing_req}")
        lines.append(f"Optional tools: {OPTIONAL_TOOLS}")
        lines.append(f"Missing optional: {missing_opt}\n")
        self.report.setPlainText("\n".join(lines))
        self.ctx.selections["checks"] = {
            "missing_required": missing_req,
            "missing_optional": missing_opt,
        }

    def isComplete(self) -> bool:
        # Allow going next even if optional are missing; block if required missing
        miss = self.ctx.selections.get("checks", {}).get("missing_required", [])
        return len(miss) == 0
