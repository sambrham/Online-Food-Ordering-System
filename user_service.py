
from user import User

class UserService:
    def __init__(self):
        self.users = []

    def register(self, name, email, password):
        for user in self.users:
            if user.email == email:
                print("Email already registered!")
                return

        user = User(name, email, password)
        self.users.append(user)
        print("Registration successful!")

    def login(self, email, password):
        for user in self.users:
            if user.login(email, password):
                print("Login successful!")
                return user

        print("Invalid email or password!")
        return None
