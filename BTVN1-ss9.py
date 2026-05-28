# 1. Phân tích
# delivery_orders.insert(0, "GE000")
# - Sau khi chạy câu lệnh thì đơn hàng "GE000" sẽ được thêm vào đầu danh sách
# delivery_orders[1] = "GE002-UPDATED"
# - Dòng này sửa sai đơn hàng cần cập nhật do thêm đơn hàng "GE000" vào đầu nên đơn hàng "GE002" sẽ
#   nằm ở vị trí index thứ 2 chứ không còn là 1 nữa nên dẫn đến cập nhật sai
# delivery_orders.remove(3)
# - Dòng này lỗi do remove()xóa theo giá trị chứ không xóa theo vị trí

# Code hoàn chỉnh:
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

delivery_orders.append("GE004")
delivery_orders.insert(0, "GE000")
delivery_orders[2] = "GE002-UPDATED"
delivery_orders.remove("GE003-CANCEL")
transferred_order = delivery_orders.pop()
print(f'Danh sách đơn hàng còn lại: {delivery_orders}')
print(f'Đơn hàng được bàn giao: {transferred_order}')