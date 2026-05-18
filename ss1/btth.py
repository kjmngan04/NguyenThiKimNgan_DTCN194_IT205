import random

full_name = input('Nhập tên bệnh nhân: ');
gender = input('Nhập giới tính: ');

date_of_birth = int(input('Nhập năm sinh'));

patient_id = 'BN' + str(date_of_birth) + str(random.randint(100, 999));
phone = input('.Số điện thoại: ');
email_email = input('Email: ');
trieu_chung = input('Triệu chứng ban đầu: ');
price = float(input('Chi phi kham: '));

print('-- Thẻ Bệnh Nhân')
print('Mã bệnh nhân', type(patient_id));
print('Tên',full_name);
print('Gioi tính', gender);
print('Năm sinh', type(date_of_birth));
print('Điện thoại',phone);
print('Email', email_email);
print('Triệu chứng', trieu_chung);
print('Chi phí', type(price));



