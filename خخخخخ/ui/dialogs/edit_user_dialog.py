from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QComboBox,
    QMessageBox
)

from services.user_service import UserService



class EditUserDialog(QDialog):

    def __init__(self, user):
        super().__init__()

        self.user = user

        self.setWindowTitle("Edit User")
        self.resize(350,320)

        layout = QVBoxLayout()

        layout.addWidget(QLabel("Username"))

        self.username = QLineEdit(user[1])

        layout.addWidget(self.username)

        layout.addWidget(QLabel("Role"))

        self.role = QComboBox()

        self.role.addItems(["user","admin"])

        self.role.setCurrentText(user[2])

        layout.addWidget(self.role)

        layout.addWidget(QLabel("Extend Subscription"))

        self.days = QComboBox()

        self.days.addItems([
            "0",
            "7",
            "30",
            "90",
            "365"
        ])

        layout.addWidget(self.days)

        self.save = QPushButton("Save")

        self.save.clicked.connect(self.save_user)

        layout.addWidget(self.save)

        self.setLayout(layout)

    def save_user(self):

        try:

            UserService.edit(
                self.user[0],
                self.username.text(),
                self.role.currentText(),
                self.days.currentText()
            )

            QMessageBox.information(
                self,
                "Success",
                "User Updated Successfully."
            )

            self.accept()

        except Exception as e:

             QMessageBox.warning(
                self,
                "Error",
                str(e)
            )

        QMessageBox.information(
            self,
            "Success",
            "User Updated."
        )

        self.accept()