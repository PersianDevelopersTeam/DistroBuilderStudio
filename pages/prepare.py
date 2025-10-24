# pages/prepare.py
from __future__ import annotations
from PyQt6.QtWidgets import (
    QWizardPage, QFormLayout, QLineEdit, QComboBox
)

from core.config import ProjectContext

INITS = ["systemd", "runit", "s6", "openrc"]
KERNELS = ["linux", "linux-lts", "linux-zen"]

class PagePrepare(QWizardPage):
    def __init__(self, ctx: ProjectContext):
        super().__init__()
        self.ctx = ctx
        self.setTitle("Prepare ISO Settings")
        self.setSubTitle("Base options for the ISO build")

        form = QFormLayout(self)

        self.edit_iso = QLineEdit("pdt-arch")
        form.addRow("ISO name:", self.edit_iso)

        self.edit_label = QLineEdit("PDT_ARCH")
        form.addRow("ISO label:", self.edit_label)

        self.combo_kernel = QComboBox(); self.combo_kernel.addItems(KERNELS)
        form.addRow("Kernel:", self.combo_kernel)

        self.combo_init = QComboBox(); self.combo_init.addItems(INITS)
        form.addRow("Init system:", self.combo_init)

        self.edit_hostname = QLineEdit("pdt-live")
        form.addRow("Hostname:", self.edit_hostname)

    def validatePage(self) -> bool:
        self.ctx.selections.update({
            "iso_name": self.edit_iso.text().strip(),
            "iso_label": self.edit_label.text().strip(),
            "kernel": self.combo_kernel.currentText(),
            "init": self.combo_init.currentText(),
            "hostname": self.edit_hostname.text().strip(),
            "distro_meta": self.ctx.distro_meta,
        })
        return True
