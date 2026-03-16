class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    @classmethod
    def from_string(cls, data_string):
        name, age_str = data_string.split("-")
        return cls(name, int(age_str))
    def __str__(self):
        return f"Person(Tên: {self.name}, Tuổi: {self.age})"
p1 = Person("An", 25)
print(f"Khởi tạo thường: {p1}")
input_data = "Nam-20"
p2 = Person.from_string(input_data)
print(f"Khởi tạo từ chuỗi: {p2}")