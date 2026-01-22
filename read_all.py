from db_config import User


def display_all_user():
    users = User.select()
    for person in users:
        print(f"Name: {person.name} Age: {person.age}")


if __name__ == "__main__":
    display_all_user()
