raw_name = input("Nhap ho ten cua ban: ")
word=raw_name.split()
normalized_name = " ".join(word.capitalize() for word in word)
print(f"Ten cua ban sau khi chuan hoa: '{normalized_name}'")