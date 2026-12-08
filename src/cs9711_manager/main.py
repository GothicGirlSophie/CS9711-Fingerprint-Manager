"""Main window for CS9711 Fingerprint Manager."""

import sys

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QFrame,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from cs9711_manager.device import detect_cs9711
from cs9711_manager.fingerprint import check_fprintd


APP_STYLE = """
QMainWindow, QWidget {
    background-color: #111018;
    color: #eeeaf5;
    font-family: "Noto Sans";
    font-size: 13px;
}

QLabel#title {
    color: #f5eaff;
    font-size: 26px;
    font-weight: bold;
}

QLabel#subtitle {
    color: #a99bb8;
    font-size: 12px;
}

QFrame#card {
    background-color: #1c1926;
    border: 1px solid #393044;
    border-radius: 12px;
}

QLabel#card_title {
    color: #d7a8ff;
    font-size: 15px;
    font-weight: bold;
}

QLabel#status {
    color: #ff83d2;
    font-size: 19px;
    font-weight: bold;
}

QLabel#details {
    color: #bdb4c9;
    font-size: 12px;
}

QPushButton {
    background-color: #8d3c91;
    color: white;
    border: none;
    border-radius: 8px;
    padding: 10px 18px;
    font-weight: bold;
}

QPushButton:hover {
    background-color: #a64eaa;
}

QPushButton:pressed {
    background-color: #713075;
}

QLabel#footer {
    color: #756b80;
    font-size: 11px;
}
"""


class StatusCard(QFrame):
    """Reusable dashboard status card."""

    def __init__(self, title: str, parent=None):
        super().__init__(parent)
        self.setObjectName("card")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 16, 18, 16)
        layout.setSpacing(9)

        self.title_label = QLabel(title)
        self.title_label.setObjectName("card_title")

        self.status_label = QLabel("Wird geprüft ...")
        self.status_label.setObjectName("status")

        self.details_label = QLabel("")
        self.details_label.setObjectName("details")
        self.details_label.setWordWrap(True)
        self.details_label.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextSelectableByMouse
        )

        layout.addWidget(self.title_label)
        layout.addWidget(self.status_label)
        layout.addWidget(self.details_label)
        layout.addStretch()

    def update_status(self, status: str, details: str):
        self.status_label.setText(status)
        self.details_label.setText(details)


class MainWindow(QMainWindow):
    """Main application window."""

    def __init__(self):
        super().__init__()

        self.setWindowTitle("CS9711 Fingerprint Manager")
        self.resize(760, 520)
        self.setMinimumSize(620, 420)

        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QVBoxLayout(central)
        main_layout.setContentsMargins(28, 24, 28, 20)
        main_layout.setSpacing(18)

        header = QVBoxLayout()

        title = QLabel("CS9711 Fingerprint Manager")
        title.setObjectName("title")

        subtitle = QLabel(
            "GothicGirlSophie Edition  •  Linux Fingerprint Diagnostics"
        )
        subtitle.setObjectName("subtitle")

        header.addWidget(title)
        header.addWidget(subtitle)
        main_layout.addLayout(header)

        self.device_card = StatusCard("USB-SENSOR")
        self.fprintd_card = StatusCard("FPRINTD-SERVICE")

        main_layout.addWidget(self.device_card)
        main_layout.addWidget(self.fprintd_card)

        button_row = QHBoxLayout()

        self.refresh_button = QPushButton("Status aktualisieren")
        self.refresh_button.clicked.connect(self.refresh_status)

        button_row.addWidget(self.refresh_button)
        button_row.addStretch()

        main_layout.addLayout(button_row)
        main_layout.addStretch()

        footer = QLabel(
            "Version 0.1.0  •  Open Source  •  MIT License"
        )
        footer.setObjectName("footer")
        footer.setAlignment(Qt.AlignmentFlag.AlignCenter)

        main_layout.addWidget(footer)

        self.refresh_status()

    def refresh_status(self):
        """Refresh device and fprintd diagnostics."""
        self.refresh_button.setEnabled(False)
        self.refresh_button.setText("Prüfe ...")
        QApplication.processEvents()

        device = detect_cs9711()

        if device.detected:
            self.device_card.update_status(
                "Sensor erkannt",
                device.details,
            )
        else:
            self.device_card.update_status(
                device.name,
                device.details,
            )

        fprintd_status, fprintd_details = check_fprintd()
        self.fprintd_card.update_status(
            fprintd_status,
            fprintd_details,
        )

        self.refresh_button.setEnabled(True)
        self.refresh_button.setText("Status aktualisieren")


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("CS9711 Fingerprint Manager")
    app.setStyleSheet(APP_STYLE)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
