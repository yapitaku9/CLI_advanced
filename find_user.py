from db_config import User


def find_user():
    find_user_name = input("User Name > ")
    user = User.select()
    name_list = []
    for i in user:
        name_list.append(i.name)

    if find_user_name in name_list:
        display_name = User.get(User.name == {find_user_name})
        print(f"Name: {display_name.name} Age: {display_name.age}")

    else:
        print(f"Sorry, {find_user_name} is not found")


if __name__ == "__main__":
    find_user()
