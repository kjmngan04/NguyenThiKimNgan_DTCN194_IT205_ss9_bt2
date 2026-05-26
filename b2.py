#4. Yêu cầu
#Với vai trò kỹ sư phần mềm của Rikkei Education, hãy thực hiện:

#(1) Phân tích lỗi
#Hãy trả lời các câu hỏi sau:

#Sau khi chạy dòng lệnh dưới đây, danh sách express_orders thay đổi như thế nào?
#express_orders.insert(0, "GE100-FAST")
#toàn bộ phần tử cũ bị dịch sang phải
 
#Vì sao dòng sau sửa nhầm đơn hàng "GE101" thay vì sửa "GE102-WRONG"?
#express_orders[1] = "GE102-UPDATED"
# vì trước đó đã chèn express_orders[0] = "GE100-UPDATED" nên GE101 sẽ tự động
# bị đẩy sang phải nên dẫn đến nhầm lẫn

#Sau khi chèn "GE100-FAST" vào đầu danh sách, "GE102-WRONG" đang nằm ở index nào?
#2

#Vì sao dòng sau không xóa đúng đơn hàng bị hủy?
#express_orders.pop(3)
# vì dùng pop, lẽ ra phải dùng remove
 
#Nếu muốn xóa đúng đơn hàng "GE103-CANCEL", nên dùng remove() như thế nào?
#express_orders.remove("GE103-CANCEL")

#Phương thức pop() không truyền index sẽ lấy phần tử ở đâu trong danh sách?
#lấy phần tử cuối cùng của danh sách

#Vì sao dòng sau lấy sai đơn hàng đang giao?
#current_order = express_orders.pop()
#dùng pop là sai
 
#Muốn lấy đơn hàng đầu tiên trong danh sách ra để giao, cần viết lệnh như thế nào?
#current_order = express_orders.pop(0)

#Muốn chương trình cho ra kết quả đúng, cần sửa lại những dòng nào?
#sửa, xóa, lấy 
#(2) Sửa lỗi
# Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
express_orders.append("GE104")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
express_orders.insert(0, "GE100-FAST")

# Sửa mã đơn hàng bị nhập sai 
express_orders[2] = "GE102-UPDATED"

# Xóa đơn hàng bị khách hủy  
express_orders.remove("GE103-CANCEL")

# Lấy đơn hàng đầu tiên ra để bắt đầu giao 
current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)