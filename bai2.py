number_str = input("Nhap mot so nguyen: ")
total_sum= 0
for char in number_str:
    if char.isdigit():
        total_sum += int(char)
print(f"tong cac chu so cua {number_str} la: {total_sum}")
