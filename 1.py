# (1) Phân tích lỗi
# 1.Sau khi chạy:
# delivery_orders.insert(0, "GE000")
# Danh sách:
# ["GE000", "GE001", "GE002", "GE003-CANCEL", "GE004"]

# 2.Dòng:
# delivery_orders[1] = "GE002-UPDATED"
# sửa sai vì index 1 là "GE001"

# 3."GE002" nằm ở index:
# 2
 
# 4.Dòng:
# delivery_orders.remove(3)
# gây lỗi vì remove() xóa theo giá trị, không phải vị trí

# 5.remove() xóa theo:
# Giá trị

# 6.Xóa "GE003-CANCEL":
# delivery_orders.remove("GE003-CANCEL")

# 7.pop() dùng để:
# Lấy và xóa phần tử khỏi danh sách

# 8.Lỗi vì:
# transferred_order chưa được tạo

# 9.Lưu giá trị trả về của pop():
# transferred_order = delivery_orders.pop()

# (2) Code đúng
# Danh sách đơn hàng ban đầu
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
delivery_orders.append("GE004")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
delivery_orders.insert(0, "GE000")

# Sửa mã đơn hàng GE002 thành GE002-UPDATED
delivery_orders[2] = "GE002-UPDATED"

# Xóa đơn hàng bị khách hủy
delivery_orders.remove("GE003-CANCEL")

# Lấy đơn hàng cuối cùng ra để bàn giao cho tài xế khác
transferred_order = delivery_orders.pop()

print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)