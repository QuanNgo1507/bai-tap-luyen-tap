class Product:
    def __init__(self, price):
        self.price = price
    @property
    def price(self):
        return self._price
    @price.setter
    def price(self, value):
        if value > 0:
            self._price = value
        else:
            print("Lỗi: Giá sản phẩm phải lớn hơn 0!")
            if not hasattr(self, '_price'):
                self._price = 0
    def __str__(self):
        return f"Thông tin sản phẩm - Giá: {self._price:,} VNĐ"
p1 = Product(150000)
print(p1)
p1.price = -500
print(f"Giá sau khi thử gán số âm: {p1.price}")
p1.price = 200000
print(f"Giá sau khi cập nhật mới: {p1.price}")