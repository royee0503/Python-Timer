import sys
import platform
if platform.system() == "Windows":
    import winsound

from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QMessageBox
)
from PySide6.QtCore import QTimer, Qt
from PySide6.QtGui import QIntValidator


class CountdownTimer(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("倒數計時器")
        self.resize(360, 280)

        # === 顯示區 ===
        self.label = QLabel("00:00:00", self)
        self.label.setStyleSheet("font-size: 36px; font-weight: bold;")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # === 輸入欄位：小時 / 分 / 秒 ===
        input_layout = QHBoxLayout()
        self.hour_input = QLineEdit()
        self.hour_input.setPlaceholderText("小時 (0~999)")
        self.hour_input.setValidator(QIntValidator(0, 999))  # 小時限制 0~999
        self.hour_input.setFixedWidth(100)

        self.min_input = QLineEdit()
        self.min_input.setPlaceholderText("分鐘")
        self.min_input.setValidator(QIntValidator(0, 999999))  # 無上限
        self.min_input.setFixedWidth(100)

        self.sec_input = QLineEdit()
        self.sec_input.setPlaceholderText("秒數")
        self.sec_input.setValidator(QIntValidator(0, 999999))  # 無上限
        self.sec_input.setFixedWidth(100)

        input_layout.addWidget(self.hour_input)
        input_layout.addWidget(self.min_input)
        input_layout.addWidget(self.sec_input)

        # === 小提示文字 ===
        self.tip_label = QLabel("小提示：分鐘、秒數欄位可輸入任意數字，會自動換算")
        self.tip_label.setStyleSheet("color: gray; font-size: 12px;")
        self.tip_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # === 控制按鈕 ===
        btn_layout = QHBoxLayout()
        self.start_btn = QPushButton("開始")
        self.pause_btn = QPushButton("暫停")
        self.reset_btn = QPushButton("重設")

        for btn in (self.start_btn, self.pause_btn, self.reset_btn):
            btn.setFixedHeight(40)
            btn.setMinimumWidth(90)

        btn_layout.addStretch(1)
        btn_layout.addWidget(self.start_btn)
        btn_layout.addSpacing(10)
        btn_layout.addWidget(self.pause_btn)
        btn_layout.addSpacing(10)
        btn_layout.addWidget(self.reset_btn)
        btn_layout.addStretch(1)

        # === 主排版 ===
        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addLayout(input_layout)
        layout.addWidget(self.tip_label)  # 加入小提示
        layout.addLayout(btn_layout)
        self.setLayout(layout)

        # === 計時器 ===
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_timer)

        # === 信號連接 ===
        self.start_btn.clicked.connect(self.start_timer)
        self.pause_btn.clicked.connect(self.pause_resume_timer)
        self.reset_btn.clicked.connect(self.reset_timer)

        # 狀態變數
        self.remaining_time = 0
        self.is_paused = False

    def start_timer(self):
        if not self.timer.isActive():
            try:
                hours = int(self.hour_input.text() or 0)
                minutes = int(self.min_input.text() or 0)
                seconds = int(self.sec_input.text() or 0)
            except ValueError:
                QMessageBox.warning(self, "格式錯誤", "請輸入非負整數！")
                return

            # ✅ 自動進位功能
            self.remaining_time = hours * 3600 + minutes * 60 + seconds

            if self.remaining_time > 0:
                self.timer.start(1000)
                self.update_display()
                self.pause_btn.setEnabled(True)
                self.is_paused = False
                self.pause_btn.setText("暫停")
            else:
                QMessageBox.warning(self, "錯誤", "請輸入大於 0 的時間！")

    def update_timer(self):
        if self.remaining_time > 0:
            self.remaining_time -= 1
            self.update_display()
        else:
            self.timer.stop()
            self.label.setText("時間到！")
            self.pause_btn.setEnabled(False)
            if platform.system() == "Windows":
                for _ in range(3):
                    winsound.Beep(1000, 500)

    def update_display(self):
        hours = self.remaining_time // 3600
        minutes = (self.remaining_time % 3600) // 60
        seconds = self.remaining_time % 60
        hour_str = f"{hours:02}" if hours < 100 else str(hours)
        self.label.setText(f"{hour_str}:{minutes:02}:{seconds:02}")

    def pause_resume_timer(self):
        if self.timer.isActive():
            self.timer.stop()
            self.is_paused = True
            self.pause_btn.setText("繼續")
        else:
            if self.remaining_time > 0 and self.is_paused:
                self.timer.start(1000)
                self.is_paused = False
                self.pause_btn.setText("暫停")

    def reset_timer(self):
        self.timer.stop()
        self.remaining_time = 0
        self.label.setText("00:00:00")
        self.hour_input.clear()
        self.min_input.clear()
        self.sec_input.clear()
        self.is_paused = False
        self.pause_btn.setText("暫停")
        self.pause_btn.setEnabled(True)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CountdownTimer()
    window.show()
    sys.exit(app.exec())