from db_config import User


def delete_user():
    delete_user_name = input("User Name > ")
    user = User.select()
    name_list = []
    for i in user:
        name_list.append(i.name)

    if delete_user_name in name_list:
        delete_name = User.get(User.name == {delete_user_name})
        delete_name.delete_instance()
        print(f"User {delete_user_name} is deleted")

    else:
        print(f"{delete_user_name} is not found")


if __name__ == "__main__":
    delete_user()
