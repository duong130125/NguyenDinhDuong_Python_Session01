# Yêu cầu người dùng nhập chuỗi số
string_number = input("Nhập một chuỗi số (0 hoặc 1): ")

# Chuyển đổi sang bool
# Quy ước: "1" → True, "0" → False
boolean_value = bool(int(string_number))

# In kết quả
print("Giá trị boolean sau khi chuyển đổi là:", boolean_value)
