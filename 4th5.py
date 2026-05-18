ten_sinh_vien = "An"
so_luong_san_pham =10
diem_trung_binh = 8.5
is_active = True
Max_RETRY = 3#hằng số

#khai báo các biến khác nhau
ten_sinh_vien = "Yến Xôi"
tuoi = 18 #("cho trẻ")
diem_thi = 10
la_sinh_vien = False

#gán nhiều biến cùng lúc
x = y = z = 0

#hoán đổi giá trị không cần biến tạm
a, b = 10, 20
print(a, b) #10 20
a, b = b, a
print(a, b) #20 10

#kiểm tra kiểu dữ liệu
print(type(tuoi)) # <class 'str'>

#khai báo chuỗi
ten = "Yến Xôi"
truong = 'Cao đẳng Việt Mỹ'
mo_ta = """đây là chuỗi nhiều dong"""

#f-string (python 3.6+) - chuỗi định dạng
tuoi = 18
thong_bao = f"xin chào {ten}, {tuoi} tuổi!"
print(thong_bao)

#các phương thức hữu ích
print(ten.upper()) #YẾN XÔI
print(ten.lower()) #yến xôi
print(len(ten)) #13 (độ dài chuỗi)
print(ten.replace("Yến", "VAnh"))

#nối chuỗi
ho = "Yến"
ten = "Xôi"
ho_ten = ho + "" + ten

#lặp chuỗi
dau_sao = "*" * 10
#***********

#cắt chuỗi(slicing)
s = "Python"
print(s[0])   #P
print(s[-1])  #n
print(s[1:4]) #yth

#kiểm tra chuỗi
print("Py" in "Python") #True
print(s.startswith("Py")) #True
print(s.endswith("on")) #True