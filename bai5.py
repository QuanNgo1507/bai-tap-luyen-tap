class User:
    def __init__(self, user_id):
        self._id = user_id

    @property
    def id(self):
        return self._id
user1 = User(1001)
print(f"ID của người dùng là: {user1.id}")
try:
    user1.id = 2002
except AttributeError as e:
    print(f"Lỗi: {e}")