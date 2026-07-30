
from database import update_user


from database import (
    get_users,
    add_user,
    delete_user,
    get_statistics
)

class UserService:

    @staticmethod
    def all_users():
        return get_users()

    @staticmethod
    def statistics():
        return get_statistics()

    @staticmethod
    def create(username, password, role, days):
        add_user(username, password, role, days)

    @staticmethod
    def remove(user_id):
        delete_user(user_id)


    @staticmethod
    def edit(user_id, username, role, days):
        update_user(
            user_id,
            username,
            role,
            days
        )