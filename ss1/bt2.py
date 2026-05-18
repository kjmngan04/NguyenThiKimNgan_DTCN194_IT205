print('-- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN--');
name_patient = input('Nhập tên bệnh nhân: ');
weight = input('Nhập cân nặng bệnh nhân: ');

print('Kiểm tra dữ liệu lưu trữ');
print('Bệnh nhân: ', name_patient);
print('Cân nặng đã nhập', weight);

#Trưởng nhóm IT viết thêm dòng này để kiểm tra dữ liệu của cân nặng

print('Cảnh Báo - Kiểu dữ liệu đang lưu là: ', type(weight));

#4. Yêu cầu
#Với vai trò kỹ sư phần mềm bảo trì hệ thống, hãy thực hiện:

#(1) Phân tích lỗi
#Dò luồng thực thi của chương trình (trace code)
#Giải thích đặc điểm của hàm input() trong Python
# hàm input có tác dụng cho người dùng nhập

#Chỉ ra nguyên nhân tại sao dữ liệu nhập là số nhưng lại được lưu dưới dạng chuỗi
#vì khi 

#(2) Sửa lỗi
#Viết lại mã nguồn đúng chuẩn, áp dụng ép kiểu dữ liệu (Type Casting)
#Đảm bảo sau khi sửa, lệnh kiểm tra print(type(cân_nặng)) phải trả về <class 'float'>

#sửa
print('-- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN--');
name_patient = input('Nhập tên bệnh nhân: ');
weight = float(input('Nhập cân nặng bệnh nhân: '));

print('Kiểm tra dữ liệu lưu trữ');
print('Bệnh nhân: ', name_patient);
print('Cân nặng đã nhập', weight);

#Trưởng nhóm IT viết thêm dòng này để kiểm tra dữ liệu của cân nặng

print('Cảnh Báo - Kiểu dữ liệu đang lưu là: ', type(weight));
