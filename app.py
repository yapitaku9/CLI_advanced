from db_config import User
from read_all import display_all_user
from add_user import add_user
from quit_app import quit_app
from find_user import find_user
from delete_user import delete_user
from edit_user import edit_user


# 'r' は読み込みモード（read）を意味します
with open("introduction.txt", "r", encoding="utf-8") as f:
    intro = f.read()  # ファイル全体を一括で読み込む
    print(intro)


while True:

    your_command = input("your command > ").upper()

    if your_command == "S":
        display_all_user()

    elif your_command == "A":
        add_user()

    elif your_command == "F":
        find_user()

    elif your_command == "D":
        delete_user()

    elif your_command == "E":
        edit_user()

    elif your_command == "Q":
        quit_app()
        break

    else:
        print(f"{your_command}: command not found")
        continue
