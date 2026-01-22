def valid_user(new_user_name, new_user_age):
    # ブランクの場合
    if not new_user_name:
        print("User name can't be blank")
        return False
    if not new_user_age:
        print("age can't be blank")
        return False

    # ユーザー名は1文字以上20文字以下であること
    if not (1 <= len(new_user_name) <= 20):
        print("User name is too long(maximun is 20 characters)")
        return False

    # 年齢は整数であること
    if isinstance(new_user_age, str) and "." in new_user_age:
        print("Age is not positive integer")
        return False

    # 年齢は正の数であること
    if int(new_user_age) < 0:
        print("Age is not positive integer")
        return False

    # 年齢は0以上120以下であること
    if not (0 <= int(new_user_age) <= 120):
        print("Age is grater than 120")
        return False

    return True
