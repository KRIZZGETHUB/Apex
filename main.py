#!/usr/bin/env python3
"""
Apex — All-in-one Mac gaming utility (Auto Clicker)
Website: https://getapexnet.vercel.app
Hotkey: F6 = Start/Stop clicking.

DISCLAIMER: Only use in games that allow auto-clicking. Many Roblox games
ban auto-clickers. Use at your own risk.
"""

import sys
import threading
import time

from PyQt6.QtCore import Qt, pyqtSignal, QObject, QUrl
from PyQt6.QtGui import QDesktopServices, QFont, QColor, QPalette, QIcon
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QSlider, QRadioButton, QGroupBox,
    QCheckBox, QSpinBox,
)
from pynput.mouse import Button, Controller
from pynput.keyboard import Listener, Key

APP_NAME = "Apex"
APP_VERSION = "1.0.0"
WEBSITE_URL = "https://getapexnet.vercel.app"
DOWNLOAD_URL = "https://getapexnet.vercel.app/#download"

HOTKEY = Key.f6


class ClickerWorker(QObject):
    clicking = False
    button = Button.left
    cps = 10
    click_count = 0
    limit = None

    stopped = pyqtSignal()
    count_updated = pyqtSignal(int)

    def start_clicking(self):
        self.clicking = True
        self.click_count = 0
        threading.Thread(target=self._click_loop, daemon=True).start()

    def stop_clicking(self):
        self.clicking = False

    def _click_loop(self):
        try:
            mouse = Controller()
        except Exception as e:
            print(f"Could not access the mouse: {e}")
            self.stopped.emit()
            return
        while self.clicking:
            if self.limit and self.click_count >= self.limit:
                self.clicking = False
                self.stopped.emit()
                break
            mouse.click(self.button)
            self.click_count += 1
            self.count_updated.emit(self.click_count)
            time.sleep(1.0 / self.cps)
        if not self.clicking:
            self.stopped.emit()


def apply_dashboard_theme(app):
    app.setStyle("Fusion")
    palette = QPalette()
    palette.setColor(QPalette.ColorRole.Window, QColor(11, 13, 17))
    palette.setColor(QPalette.ColorRole.WindowText, QColor(230, 230, 230))
    palette.setColor(QPalette.ColorRole.Base, QColor(18, 21, 27))
    palette.setColor(QPalette.ColorRole.AlternateBase, QColor(30, 34, 43))
    palette.setColor(QPalette.ColorRole.ToolTipBase, QColor(22, 26, 34))
    palette.setColor(QPalette.ColorRole.ToolTipText, QColor(230, 230, 230))
    palette.setColor(QPalette.ColorRole.Text, QColor(230, 230, 230))
    palette.setColor(QPalette.ColorRole.Button, QColor(35, 39, 52))
    palette.setColor(QPalette.ColorRole.ButtonText, QColor(255, 255, 255))
    palette.setColor(QPalette.ColorRole.BrightText, QColor(200, 60, 60))
    palette.setColor(QPalette.ColorRole.Link, QColor(80, 145, 210))
    palette.setColor(QPalette.ColorRole.Highlight, QColor(80, 145, 210))
    palette.setColor(QPalette.ColorRole.HighlightedText, QColor(255, 255, 255))
    app.setPalette(palette)


class DashboardCard(QGroupBox):
    def __init__(self, title):
        super().__init__(title)
        self.setStyleSheet("""
            QGroupBox {
                color: #9ca3af;
                font-weight: 700;
                font-size: 12px;
                border: 1px solid #1f2937;
                border-radius: 12px;
                margin-top: 8px;
                padding: 18px;
                background-color: #12151b;
            }
            QGroupBox::title { subcontrol-origin: margin; left: 14px; padding: 0 8px; }
            QLabel { color: #d1d5db; font-size: 13px; }
            QRadioButton, QCheckBox { color: #d1d5db; font-size: 13px; spacing: 8px; }
            QSlider::groove:horizontal { height: 6px; background: #1f2937; border-radius: 3px; }
            QSlider::handle:horizontal {
                background: #3b82f6; width: 18px; height: 18px;
                margin: -6px 0; border-radius: 9px;
            }
            QSpinBox {
                background: #1e293b; border: 1px solid #334155; border-radius: 8px;
                color: #f9fafb; padding: 6px 10px; font-size: 14px;
            }
        """)


class ApexApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Apex — Clicker Dashboard")
        self.setGeometry(100, 100, 680, 560)

        self.worker = ClickerWorker()
        self.worker.count_updated.connect(self.update_count)
        self.worker.stopped.connect(self.on_stop)

        self.init_ui()
        self.setup_hotkey()

    def init_ui(self):
        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QVBoxLayout(central)
        main_layout.setContentsMargins(32, 28, 32, 20)
        main_layout.setSpacing(16)

        # ===== HEADER (matches getapexnet.vercel.app) =====
        header_row = QHBoxLayout()

        header_text = QVBoxLayout()
        title = QLabel("Apex")
        title.setFont(QFont("SF Pro Display", 26, QFont.Weight.Bold))
        title.setStyleSheet("color: #ffffff;")
        tagline = QLabel("Click. Tweak. Dominate.")
        tagline.setStyleSheet("color: #93c5fd; font-size: 14px; font-weight: 600;")
        meta = QLabel("v1.0.0 · macOS 13+ · Free · For Mac")
        meta.setStyleSheet("color: #6b7280; font-size: 12px;")
        header_text.addWidget(title)
        header_text.addWidget(tagline)
        header_text.addWidget(meta)
        header_row.addLayout(header_text)
        header_row.addStretch()

        # Website + Download buttons
        web_btn = QPushButton("🌐 Visit Website")
        web_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        web_btn.setStyleSheet("""
            QPushButton {
                background-color: #1e293b; color: #e2e8f0;
                border: 1px solid #334155; border-radius: 8px;
                padding: 10px 16px; font-size: 13px; font-weight: 600;
            }
            QPushButton:hover { background-color: #2d3a4f; border-color: #3b82f6; }
        """)
        web_btn.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(WEBSITE_URL)))

        dl_btn = QPushButton("⬇ Download Page")
        dl_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        dl_btn.setStyleSheet("""
            QPushButton {
                background-color: #1d4ed8; color: #ffffff;
                border: none; border-radius: 8px;
                padding: 10px 16px; font-size: 13px; font-weight: bold;
            }
            QPushButton:hover { background-color: #1e40af; }
        """)
        dl_btn.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(DOWNLOAD_URL)))

        header_row.addWidget(web_btn)
        header_row.addWidget(dl_btn)
        main_layout.addLayout(header_row)

        # Top row: Activation + Click Rate
        top_row = QHBoxLayout()
        top_row.setSpacing(16)

        act_card = DashboardCard("ACTIVATION")
        act_layout = QVBoxLayout(act_card)
        key_row = QHBoxLayout()
        key_row.addWidget(QLabel("Activation Key:"))
        self.hotkey_label = QLabel("F6")
        self.hotkey_label.setStyleSheet(
            "background: #1e3a8a; color: #93c5fd; padding: 6px 16px;"
            "border-radius: 8px; font-weight: bold; font-size: 14px;"
        )
        key_row.addWidget(self.hotkey_label)
        key_row.addStretch()
        act_layout.addLayout(key_row)

        mode_row = QHBoxLayout()
        self.mode_hold = QRadioButton("Hold")
        self.mode_toggle = QRadioButton("Toggle")
        self.mode_toggle.setChecked(True)
        mode_row.addWidget(self.mode_hold)
        mode_row.addWidget(self.mode_toggle)
        mode_row.addStretch()
        act_layout.addLayout(mode_row)
        top_row.addWidget(act_card, stretch=1)

        rate_card = DashboardCard("CLICK RATE")
        rate_layout = QVBoxLayout(rate_card)
        cps_row = QHBoxLayout()
        self.cps_value = QLabel("10.0")
        self.cps_value.setFont(QFont("SF Pro", 20, QFont.Weight.Bold))
        self.cps_value.setStyleSheet("color: #ffffff;")
        cps_row.addWidget(self.cps_value)
        cps_row.addWidget(QLabel("Clicks per second"))
        cps_row.addStretch()
        rate_layout.addLayout(cps_row)

        self.slider = QSlider(Qt.Orientation.Horizontal)
        self.slider.setRange(1, 200)
        self.slider.setValue(100)
        self.slider.valueChanged.connect(self.update_cps)
        rate_layout.addWidget(self.slider)
        top_row.addWidget(rate_card, stretch=1)
        main_layout.addLayout(top_row)

        # Middle row: Mouse Button + Click Limit
        mid_row = QHBoxLayout()
        mid_row.setSpacing(16)

        mouse_card = DashboardCard("MOUSE BUTTON")
        mouse_layout = QVBoxLayout(mouse_card)
        self.btn_left = QRadioButton("Left Button")
        self.btn_left.setChecked(True)
        self.btn_middle = QRadioButton("Middle Button")
        self.btn_right = QRadioButton("Right Button")
        for b in (self.btn_left, self.btn_middle, self.btn_right):
            mouse_layout.addWidget(b)
        mid_row.addWidget(mouse_card, stretch=1)

        limit_card = DashboardCard("CLICK LIMIT")
        limit_layout = QVBoxLayout(limit_card)
        self.limit_check = QCheckBox("Enable Click Limit")
        self.limit_check.toggled.connect(self.toggle_limit)
        limit_layout.addWidget(self.limit_check)
        limit_input_row = QHBoxLayout()
        self.limit_spin = QSpinBox()
        self.limit_spin.setRange(1, 99999)
        self.limit_spin.setValue(100)
        self.limit_spin.setEnabled(False)
        limit_input_row.addWidget(self.limit_spin)
        limit_input_row.addWidget(QLabel("Clicks"))
        limit_input_row.addStretch()
        limit_layout.addLayout(limit_input_row)
        mid_row.addWidget(limit_card, stretch=1)
        main_layout.addLayout(mid_row)

        # Status card
        status_card = DashboardCard("STATUS")
        status_layout = QVBoxLayout(status_card)
        self.status_label = QLabel("● STOPPED — Press F6 to Start")
        self.status_label.setStyleSheet(
            "color: #ef4444; font-weight: 700; font-size: 15px;"
        )
        self.counter_label = QLabel("Total clicks: 0")
        self.counter_label.setStyleSheet("color: #6b7280; font-size: 13px;")
        status_layout.addWidget(self.status_label)
        status_layout.addWidget(self.counter_label)
        main_layout.addWidget(status_card)

        # Action buttons
        btn_row = QHBoxLayout()
        btn_row.setSpacing(12)
        self.start_btn = QPushButton("▶ START")
        self.start_btn.setMinimumHeight(46)
        self.start_btn.setStyleSheet("""
            QPushButton {
                background-color: #16a34a; color: #ffffff; border: none;
                border-radius: 10px; font-size: 15px; font-weight: bold;
            }
            QPushButton:hover { background-color: #15803d; }
        """)
        self.start_btn.clicked.connect(self.start_clicking)
        self.stop_btn = QPushButton("⏹ STOP")
        self.stop_btn.setMinimumHeight(46)
        self.stop_btn.setStyleSheet("""
            QPushButton {
                background-color: #dc2626; color: #ffffff; border: none;
                border-radius: 10px; font-size: 15px; font-weight: bold;
            }
            QPushButton:hover { background-color: #b91c1c; }
        """)
        self.stop_btn.clicked.connect(self.stop_clicking)
        btn_row.addWidget(self.start_btn)
        btn_row.addWidget(self.stop_btn)
        main_layout.addLayout(btn_row)

        # ===== FOOTER (website info from getapexnet.vercel.app) =====
        footer = QLabel(
            "getapexnet.vercel.app  ·  Apex v1.0.0  ·  Free download for Mac  ·  "
            "⚠ Check each game's rules before using auto clickers"
        )
        footer.setStyleSheet("color: #4b5563; font-size: 11px; padding-top: 4px;")
        main_layout.addWidget(footer)

        main_layout.addStretch()

    def update_cps(self, value):
        cps = value / 10.0
        self.cps_value.setText(f"{cps:.1f}")
        self.worker.cps = cps

    def toggle_limit(self, enabled):
        self.limit_spin.setEnabled(enabled)
        self.worker.limit = self.limit_spin.value() if enabled else None

    def update_count(self, count):
        self.counter_label.setText(f"Total clicks: {count}")

    def get_selected_button(self):
        if self.btn_right.isChecked():
            return Button.right
        if self.btn_middle.isChecked():
            return Button.middle
        return Button.left

    def start_clicking(self):
        self.worker.button = self.get_selected_button()
        self.worker.limit = self.limit_spin.value() if self.limit_check.isChecked() else None
        self.worker.start_clicking()
        self.status_label.setText("● CLICKING — F6 to Stop")
        self.status_label.setStyleSheet(
            "color: #22c55e; font-weight: 700; font-size: 15px;"
        )

    def stop_clicking(self):
        self.worker.stop_clicking()

    def on_stop(self):
        self.status_label.setText("● STOPPED — Press F6 to Start")
        self.status_label.setStyleSheet(
            "color: #ef4444; font-weight: 700; font-size: 15px;"
        )

    def setup_hotkey(self):
        def on_press(key):
            if key == HOTKEY:
                if self.worker.clicking:
                    self.stop_clicking()
                else:
                    self.start_clicking()

        try:
            self.listener = Listener(on_press=on_press)
            self.listener.daemon = True
            self.listener.start()
        except Exception:
            self.listener = None

    def closeEvent(self, event):
        self.worker.stop_clicking()
        if getattr(self, "listener", None):
            self.listener.stop()
        event.accept()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    apply_dashboard_theme(app)
    window = ApexApp()
    window.show()
    sys.exit(app.exec())
