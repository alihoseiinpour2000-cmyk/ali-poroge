from database import check_login
from ui.dashboard import Dashboard



from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QMessageBox,
)

from PySide6.QtCore import Qt


class LoginWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("AI Trade Manager")
        self.setFixedSize(450, 550)

        self.setStyleSheet("""
            QWidget{
                background:#1E1E2F;
                color:white;
                font-size:14px;
            }

            QLineEdit{
                background:#2B2B3C;
                border:2px solid #444;
                border-radius:8px;
                padding:8px;
                color:white;
            }

            QPushButton{
                background:#00A8FF;
                border:none;
                border-radius:8px;
                padding:10px;
                color:white;
                font-weight:bold;
            }

            QPushButton:hover{
                background:#0090dd;
            }
        """)

        self.build_ui()

    def build_ui(self):

        title = QLabel("AI Trade Manager")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size:28px;font-weight:bold;")

        subtitle = QLabel("Login")
        subtitle.setAlignment(Qt.AlignCenter)

        self.username = QLineEdit()
        self.username.setPlaceholderText("Username")

        self.password = QLineEdit()
        self.password.setPlaceholderText("Password")
        self.password.setEchoMode(QLineEdit.Password)

        login_btn = QPushButton("Login")
        login_btn.clicked.connect(self.login)

        layout = QVBoxLayout()

        layout.addStretch()

        layout.addWidget(title)
        layout.addWidget(subtitle)

        layout.addSpacing(20)

        layout.addWidget(self.username)
        layout.addWidget(self.password)

        layout.addSpacing(15)

        layout.addWidget(login_btn)

        layout.addStretch()

        self.setLayout(layout)

    def login(self):

        username = self.username.text()
        password = self.password.text()

        role = check_login(username, password)

        if role:

            self.dashboard = Dashboard(role)
            self.dashboard.show()

            self.close()

        else:

            QMessageBox.warning(
                self,
                "Error",
                "Username or Password is incorrect"
            )


if __name__ == "__main__":
    app = QApplication([])

    window = LoginWindow()
    window.show()

    app.exec()