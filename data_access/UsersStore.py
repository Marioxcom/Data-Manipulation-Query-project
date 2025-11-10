from config.GeneralData import data_users
from utils.Plugins import Plugins

class UsersStore:
    @classmethod
    def add_user(self, name, age, city, interests):
        new_id = data_users[-1]['user_id'] + 1
        new_data = {
            'user_id': new_id,
            'name': name,
            'age': int(age),
            'city': city,
            'interests': list(interests)
        }
        data_users.append(new_data)

    @classmethod
    def read_all_users(cls):
        for user in data_users:
            print(user)

    @classmethod
    def update_user(cls, name, age, city, interests):
        for user in data_users:
            if name == user["name"]:
                user.update({'age': int(age)})
                user.update({'city': city})
                user.update({'interests': list(interests)})
                break

    @classmethod
    def delete_user(self, id):
        update_id = Plugins()
        for index, user in enumerate(data_users):
            if user['user_id'] == id:
                data_users.pop(index)

                break