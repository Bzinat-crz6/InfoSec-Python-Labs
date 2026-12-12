import hashlib

class User:
    def __init__(self,login,password):
        self.login = login
        self.password_hash = hashlib.sha256(password.encode()).hexdigest()
    def check_password(self,password):
        return hashlib.sha256(password.encode()).hexdigest() == self.password_hash
    
user = User("alice", "my_secure_password")

print(user.check_password("my_secure_password"))
print(user.check_password("wronf_password"))
