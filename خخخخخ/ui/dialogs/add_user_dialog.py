from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QComboBox,
    QMessageBox
)

from database import add_user


class AddUserDialog(QDialog):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Create User")
        self.resize(350,320)

        layout = QVBoxLayout()

        layout.addWidget(QLabel("Username"))
        self.username = QLineEdit()
        layout.addWidget(self.username)

        layout.addWidget(QLabel("Password"))
        self.password = QLineEdit()
        self.password.setEchoMode(QLineEdit.Password)
        layout.addWidget(self.password)

        layout.addWidget(QLabel("Role"))
        self.role = QComboBox()
        self.role.addItems(["user","admin"])
        layout.addWidget(self.role)

        layout.addWidget(QLabel("Subscription (Days)"))
        self.days = QComboBox()
        self.days.addItems(["1","7","30","90","365"])
        layout.addWidget(self.days)

        self.save = QPushButton("Create User")
        self.save.clicked.connect(self.save_user)
        layout.addWidget(self.save)

        self.setLayout(layout)

    def save_user(self):
        try:
            add_user(
                self.username.text(),
                self.password.text(),
                self.role.currentText(),
                self.days.currentText()
            )

            QMessageBox.information(
                self,
                "Success",
                "User created successfully."
            )

            self.accept()

        except Exception as e:
            QMessageBox.warning(
                self,
                "Error",
                str(e)
            )