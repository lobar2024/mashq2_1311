class UserAccount:
    def __init__(self, username, password):
        self.username = username
        self.__password = password

    def set_password(self, new_password):
        if len(new_password) >= 8:
            self.__password = new_password
            print("Parol yangilandi.")
        else:
            print("Parol kamida 8 belgidan iborat bo‘lishi kerak.")

    def check_password(self, password):
        return self.__password == password


class AuthenticationSystem:
    def login(self, user, password):
        if user.check_password(password):
            print("Kirish muvaffaqiyatli!")
        else:
            print("Noto‘g‘ri parol!")


# Test
user = UserAccount("Ali", "12345678")
auth = AuthenticationSystem()
auth.login(user, "12345678")
