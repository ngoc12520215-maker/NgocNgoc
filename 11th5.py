# if điều kiện
#     #khối lệnh thực thi
#     #được thụt lề 4 dấu cách

#Ví dụ minh hoạ
tuoi = 18
if tuoi >=18:
    print("đủ tuổi bầu cử")


# if điều_kiện:
#     #thực thi khi True
# else:
#     #thực thi khi Felse

#ví dụ minh hoạ
diem = 45
if diem >=50:
    print("đậu")
else:
    print("rớt")


#kiểm tra độ tuổi và cơ thể
tuoi = 20
co_the = True
if tuoi >= 18 and co_the:
    print("được tham gia")
else:
    print("không đủ điều kiện")

 # kiểm tra ngoài khoảng
x = 5
if x < 0 or x > 10:
    print("ngoài khoảng")


# for biến in chuỗi_lặp :
#     #khối lệnh thực thi
#ví dụ minh hoạ
##duyệt danh sách
mon_hoc = ["Toán","lý", "hoá"]
for mon in mon_hoc :
    print("mon")
##duyệt chuỗi kí tự
for ky_tu in "python":
    print(ky_tu)


#ứng dụng Range()trong thực tế
#1.Tính tổng dãy số
tong = 0 
for i in range(1, 101):
    tong += i
print(f"tổng 1->100: {tong}")
#2.Đếm ngược 
for i in range(10, 0, -1):
    print(i)
print("phóng!")
#3.in bảng cửu chương
n = 5
for i in range(1, 11):
    print(f"{n} x {i} = {n*i}")
#4.chỉ số với enumerate()
ds = ["An", "Bình" "Chi"]
for i, ten in enumerate(ds):
    print(f"{i+1}. {ten}")

#Vòng lặp for lồng nhau
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i}x{j}={i*j}", end=" ")
    print() #xuống dòng sau mỗi hàng

ket_qua = []
for i in range(1, 6):
    if i % 2 == 0:
        ket_qua.append(i * i)
print(ket_qua)


# VÒNG LẶP WHILE
# while điều_kiện:
#     #khối lệnh thực thi khi True
#     #phải có bước cập nhật!

#Ví dụ minh hoạ
dem = 1
while dem <= 5:
    print(f"lần {dem}")
    dem += 1 #<- QUAN TRỌNG!
    print("xong")

tuoi = int(input("Nhập tuổi"))
while tuoi < 0 or tuoi > 120:
    print("tuổi không hợp lệ!")
    tuoi = int(input("nhập lại:"))
    print(f"Tuổi: {tuoi}")

bi_mat = 42
doan = 0
while doan != bi_mat:
    doan = int(input("đoán: "))
    if doan < bi_mat:
        print("nhỏ hơn!")
    elif doan > bi_mat:
        print("lớn hơn!")
    else:
        print("chính xác!")

x = 16
dem = 0
while x > 1:
    x =x // 2
    dem += 1
print(f"số lần lặp:{dem}")

for i in range(1, 11):
    if i == 5:
        print("Tìm thấy 5! dừng.")
        break
    print(i)

#giữ chỗ trong vòng lặp
for i in range(1,11):
    if i % 2 == 0:
        continue
    print(i)
for i in range(5):
    pass #sẽ viết sau

#giữ chỗ trong hàm
def xu_ly_loi ():
    pass #TODO xử lý sau

for i in range(1, 8):
    if i == 3:
        continue
    if i == 6:
        break
    print(i)

for i in range(1, 6):
    if:
        pass


#bài 2
a = float(input("Số thứ nhất: "))
b = float(input("Số thứ 2: "))
print("Tong =", a+b)
print("Hieu =", a-b)
print("Tich =", a*b)
if b != 0 : 
   print("Thuong =", a/b)
else:
   print("không chia được cho 0")

