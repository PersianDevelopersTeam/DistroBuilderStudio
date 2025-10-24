# main.py
from __future__ import annotations
import sys
from pathlib import Path
from PyQt6.QtWidgets import QApplication, QWizard, QMessageBox
from PyQt6.QtGui import QIcon

from core.config import ProjectContext
from core.builder import BuildRunner
from pages.select_distro import PageSelectDistro
from pages.initial_checks import PageInitialChecks
from pages.prepare import PagePrepare

APP_NAME = "PDT Studio"
BASE_DIR = Path(__file__).resolve().parent

class PDTWizard(QWizard):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(APP_NAME)
        icon_path = BASE_DIR / "resources/icons/app.png"
        if icon_path.exists():
            self.setWindowIcon(QIcon(str(icon_path)))

        # Shared context between pages
        self.ctx = ProjectContext(base_dir=BASE_DIR)

        # Pages
        self.page_select = PageSelectDistro(self.ctx)
        self.page_checks = PageInitialChecks(self.ctx)
        self.page_prepare = PagePrepare(self.ctx)

        self.setOption(QWizard.WizardOption.HaveHelpButton, False)
        self.setOption(QWizard.WizardOption.NoBackButtonOnStartPage, True)

        self.addPage(self.page_select)
        self.addPage(self.page_checks)
        self.addPage(self.page_prepare)

    def accept(self) -> None:
        # Called when user clicks Finish
        try:
            runner = BuildRunner(self.ctx)
            ok, msg = runner.run()
            if ok:
                QMessageBox.information(self, APP_NAME, msg)
            else:
                QMessageBox.critical(self, APP_NAME, msg)
        except Exception as e:
            QMessageBox.critical(self, APP_NAME, f"Build failed: {e}")
        finally:
            super().accept()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    wiz = PDTWizard()
    wiz.resize(900, 600)
    wiz.show()
    sys.exit(app.exec())
