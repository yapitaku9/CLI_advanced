from db_config import User
from valid_user import valid_user


def edit_user():
    edit_user_name = input("User Name > ")
    user = User.select()
    name_list = []
    for i in user:
        name_list.append(i.name)

    if edit_user_name in name_list:
        edit_name = User.get(User.name == {edit_user_name})
        new_user_name = input(f"New User Name({edit_name.name}) > ")
        new_user_age = input(f"New User Age({edit_name.age}) > ")

        if not valid_user(new_user_name=new_user_name, new_user_age=new_user_age):
            return False
        else:
            edit_name.name = new_user_name
            edit_name.age = new_user_age
            edit_name.save()
            print(f"Update user: {new_user_name}")

    else:
        print(f"{edit_user_name} is not found")


if __name__ == "__main__":
    edit_user()
