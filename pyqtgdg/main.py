import sys
import subprocess
from PyQt5.QtWidgets import *

class GDGUI(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("GNU DPKG GUI (gdgui)")
        self.resize(700,500)

        layout = QVBoxLayout()

        self.listbox = QListWidget()

        scan_btn = QPushButton("Scan Home for .deb")
        scan_btn.clicked.connect(self.scan)

        install_btn = QPushButton("Install Selected")
        install_btn.clicked.connect(self.install)

        openfm_btn = QPushButton("Open PCManFM")
        openfm_btn.clicked.connect(self.pcmanfm)

        quit_btn = QPushButton("Quit")
        quit_btn.clicked.connect(self.close)

        layout.addWidget(self.listbox)
        layout.addWidget(scan_btn)
        layout.addWidget(install_btn)
        layout.addWidget(openfm_btn)
        layout.addWidget(quit_btn)

        container = QWidget()
        container.setLayout(layout)

        self.setCentralWidget(container)

    def scan(self):
        result = subprocess.check_output(["../cgdg/gdgui-list","/home"])
        files = result.decode().split("\n")

        self.listbox.clear()
        for f in files:
            if f:
                self.listbox.addItem(f)

    def install(self):
        item = self.listbox.currentItem()
        if item:
            deb = item.text()

            subprocess.Popen([
                "xterm",
                "-bg","black",
                "-fg","white",
                "-e",
                f"sudo dpkg -i {deb}"
            ])

    def pcmanfm(self):
        subprocess.Popen(["pcmanfm"])

app = QApplication(sys.argv)
window = GDGUI()
window.show()

sys.exit(app.exec_())
