from db_config import User
from valid_user import valid_user


def add_user():
    new_user_name = input("New User Name > ")
    new_user_age = input("New User Age > ")
    # バリデーションの実行
    if not valid_user(new_user_name=new_user_name, new_user_age=new_user_age):
        return False

    else:
        user = User.select()
        name_list = []
        for i in user:
            name_list.append(i.name)

        if new_user_name not in name_list:
            User.create(name=new_user_name, age=new_user_age)
            print(f"Add New User: {new_user_name}")

        else:
            print(f"Duplicated user name {new_user_name}")


if __name__ == "__main__":
    add_user()
