from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QLabel,
    QLineEdit,
    QTableWidget,
    QTableWidgetItem,
    QMessageBox
)

from PySide6.QtCore import Qt

from database import (
    get_users,
    delete_user,
    get_statistics
)

from ui.dialogs.add_user_dialog import AddUserDialog
from ui.dialogs.edit_user_dialog import EditUserDialog


class UsersPage(QWidget):

    def __init__(self):
        super().__init__()

        self.layout = QVBoxLayout(self)

        # --------------------
        # Statistics
        # --------------------

        self.total_label = QLabel()

        self.active_label = QLabel()

        self.expired_label = QLabel()

        self.layout.addWidget(self.total_label)

        self.layout.addWidget(self.active_label)

        self.layout.addWidget(self.expired_label)

        # --------------------
        # Search
        # --------------------

        self.search = QLineEdit()

        self.search.setPlaceholderText("Search user...")

        self.search.textChanged.connect(
            self.search_users
        )

        self.layout.addWidget(self.search)

        # --------------------
        # Buttons
        # --------------------

        buttons = QHBoxLayout()

        self.refresh_btn = QPushButton("Refresh")

        self.add_btn = QPushButton("Add User")

        self.delete_btn = QPushButton("Delete User")

        self.edit_btn = QPushButton("Edit User")

        buttons.addWidget(self.refresh_btn)

        buttons.addWidget(self.add_btn)

        buttons.addWidget(self.edit_btn)

        buttons.addWidget(self.delete_btn)

        self.layout.addLayout(buttons)

        # --------------------
        # Table
        # --------------------

        self.table = QTableWidget()

        self.table.setColumnCount(4)

        self.table.setHorizontalHeaderLabels([
            "ID",
            "Username",
            "Role",
            "Expire Date"
        ])

        self.table.setSelectionBehavior(
            QTableWidget.SelectRows
        )

        self.table.setEditTriggers(
            QTableWidget.NoEditTriggers
        )

        self.layout.addWidget(self.table)

        # --------------------
        # Signals
        # --------------------

        self.refresh_btn.clicked.connect(
            self.load_users
        )

        self.add_btn.clicked.connect(
            self.open_add_dialog
        )

        self.delete_btn.clicked.connect(
            self.remove_user
        )

        self.edit_btn.clicked.connect(
            self.edit_user
        )

        self.table.doubleClicked.connect(
            self.edit_user
        )

        self.load_users()


        # ----------------------------
    # Load Users
    # ----------------------------

    def load_users(self):

        users = get_users()

        self.table.setRowCount(len(users))

        for row, user in enumerate(users):

            for col, value in enumerate(user):

                item = QTableWidgetItem(str(value))

                if col == 3:

                    from datetime import datetime

                    try:

                        expire = datetime.strptime(
                            str(value),
                            "%Y-%m-%d"
                        )

                        if expire < datetime.now():

                            item.setBackground(Qt.red)

                        else:

                            item.setBackground(Qt.green)

                    except:
                        pass

                self.table.setItem(
                    row,
                    col,
                    item
                )

        total, active, expired = get_statistics()

        self.total_label.setText(
            f"👥 Total Users : {total}"
        )

        self.active_label.setText(
            f"🟢 Active Users : {active}"
        )

        self.expired_label.setText(
            f"🔴 Expired Users : {expired}"
        )

    # ----------------------------
    # Search
    # ----------------------------

    def search_users(self):

        text = self.search.text().lower()

        for row in range(
            self.table.rowCount()
        ):

            username = self.table.item(
                row,
                1
            ).text().lower()

            self.table.setRowHidden(
                row,
                text not in username
            )

    # ----------------------------
    # Add User
    # ----------------------------

    def open_add_dialog(self):

        dialog = AddUserDialog()

        if dialog.exec():

            self.load_users()



        # ----------------------------
    # Delete User
    # ----------------------------

    def remove_user(self):

        row = self.table.currentRow()

        if row == -1:

            QMessageBox.warning(
                self,
                "Warning",
                "Please select a user."
            )

            return

        user_id = int(
            self.table.item(row,0).text()
        )

        username = self.table.item(
            row,
            1
        ).text()

        answer = QMessageBox.question(
            self,
            "Delete User",
            f"Delete user '{username}' ?",
            QMessageBox.Yes | QMessageBox.No
        )

        if answer == QMessageBox.Yes:

            delete_user(user_id)

            self.load_users()

    # ----------------------------
    # Edit User
    # ----------------------------

    def edit_user(self):

        row = self.table.currentRow()

        if row == -1:

            return

        user = (

            int(self.table.item(row,0).text()),

            self.table.item(row,1).text(),

            self.table.item(row,2).text(),

            self.table.item(row,3).text()

        )

        dialog = EditUserDialog(user)

        if dialog.exec():

            self.load_users()