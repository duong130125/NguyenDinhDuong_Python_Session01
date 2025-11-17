# Nhập chuỗi số thập phân
string_number = input("Nhập một số thập phân: ")

# Chuyển chuỗi sang float
float_number = float(string_number)

# Làm tròn số và chuyển thành số nguyên
rounded_integer = round(float_number)  # round() trả về số nguyên

# In kết quả
print("Số sau khi làm tròn và chuyển thành số nguyên:", rounded_integer)
