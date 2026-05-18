# Create - tạo
my_list = [1, "hello", 3.14]
# Read - đọc
print(my_list[0])  # output:1
# Update - cập nhật
my_list[1] = "world"
# Delete - xóa
my_list.remove("world")
my_list.pop(0)  # xóa cuối
# append() - thêm vào cuối danh sách
fruits = ["apple", "banana"]
fruits.append("cherry")
# insert() - thêm vào vị trí chỉ định
fruits: ["apple", "banana", "cherry"]
fruits.insert(1, "mango")

# remove() - Theo giá trị
#[10, 20, 30, 20]
nums.remove(20)
#kết quả
[10, 30, 20]

# pop() - Theo chỉ số
last = nums.pop()
# xoá cuối -> 20
first = nums.pop()
# xoá đầu -> 10

# kĩ thuật Slicing - Cắt lát list
# dữ liệu mẫu
data = [0, 10, 20, 30, 40, 50]
# kĩ thuật đảo ngược danh sách cực nhanh
data[::1] #->[50, 40, 30, 20, 10, 0]
# [1:3] - lấy từ vị trí 1 -> 3
data[1:3]
# -> [10, 20]

#[:2] - lấy từ dầu đến trước 2
data[:2]
# -> [0, 10]

#[::2]- lấy cách quãng 2 đơn vị
data[::2]
# ->[10, 20, 40]

#TUPLE LÀ GÌ?
#toạ độ không gian
coordinates = (10.0, 20.5)
#định nghĩa màu sắc
rgb_color = (255, 128, 0)
#tuple có 1 phần tử
single_item = (42,)

# Thao tác với Dictionary
# Thêm/cập nhật
student["email"] = "alice@uni.edu" #thêm mới
student["age"] = 21 #cập nhật
# Xoá phần tử
del student["major"]
removed = student.pop("email")
# truy cập an toàn
print(student["name"]) #alice
print(student.get("gpa", 0.0)) # tránh KeyError
# duyệt Dictionary
for key, value in student.items():
    print(f"{key}: {value}")s