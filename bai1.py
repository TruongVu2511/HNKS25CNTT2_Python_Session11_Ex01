# Thông tin sản phẩm ban đầu
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# Lấy mã sản phẩm
product_code = product_info[0]

# Lấy tên sản phẩm
product_name = product_info[1]

# Đếm số lượng thông tin sản phẩm
product_length = len(product_info)

# Cập nhật giá bán (tạo tuple mới)
product_info = ("SP001", "Áo polo nam", "Size L", 279000)

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)


# 1. Tuple product_info ban đầu có bao nhiêu phần tử?
# Tuple:
# ("SP001", "Áo polo nam", "Size L", 299000)
# có 4 phần tử.

# 2. Phần tử "SP001" đang nằm ở index nào?
# "SP001" nằm ở index 0.
# product_info[0]

# 3. Vì sao dòng sau lấy sai mã sản phẩm?
# product_code = product_info[1]
# Vì index 1 chứa "Áo polo nam" chứ không phải "SP001".
# Phải sửa thành:
# product_code = product_info[0]

# 4. Phần tử "Áo polo nam" đang nằm ở index nào?
# "Áo polo nam" nằm ở index 1.
# product_info[1]

# 5. Vì sao dòng sau lấy sai tên sản phẩm?
# product_name = product_info[2]
# Vì index 2 chứa "Size L" chứ không phải "Áo polo nam".
# Phải sửa thành:
# product_name = product_info[1]

# 6. Vì sao dòng sau gây lỗi?
# product_length = product_info.length()
# Vì Python không có phương thức length() cho tuple.
# Nên chương trình sẽ báo lỗi:
# AttributeError

# 7. Muốn đếm số phần tử trong tuple, cần dùng hàm nào?
# Dùng hàm:
# len()
# Ví dụ:
# product_length = len(product_info)

# 8. Vì sao dòng sau không hợp lệ?
# product_info[3] = 279000
# Vì tuple là kiểu dữ liệu không thể thay đổi (immutable).
# Không thể sửa trực tiếp giá trị của phần tử trong tuple.

# 9. Tuple có cho phép sửa trực tiếp phần tử không?
# Không.
# Tuple không cho phép thêm, xóa hoặc cập nhật phần tử sau khi đã tạo.

# 10. Muốn cập nhật giá bán từ 299000 thành 279000, cần xử lý như thế nào?
# Phải tạo một tuple mới:
# product_info = ("SP001", "Áo polo nam", "Size L", 279000)
# hoặc chuyển sang list, sửa giá trị rồi tạo lại tuple. Tuy nhiên với bài này cách đơn giản nhất là tạo tuple mới.