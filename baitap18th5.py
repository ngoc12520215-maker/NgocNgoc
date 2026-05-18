# bài 1
ho_ten = input("Nhập họ tên của bạn: ")
print("Xin chào:" + ho_ten)

# bài 2
a = int(input("Nhap a: "))
b = int(input("Nhap b: "))

print("Tong =", a + b)
print("Hieu =", a - b)
print("Tich =", a * b)
print("Thuong =", a / b)

# bài 3
a = float(input("Nhap a: "))
b = float(input("Nhap b: "))

if a == 0:
    if b == 0:
        print("Phương trình vô số nghiệm")
    else:
        print("Phương trình vô nghiệm")
else:
    x = -b / a
    print("Nghiệm x =", x)

# bài 4
a = float(input("Nhập vào số a: "))
b = float(input("Nhập vào số b: "))
c = float(input("Nhập vào số c: "))
if a == 0:
    if b == 0:
        if c == 0:
            print("Phương trình vô số nghiệm")
        else:
            print("Phương trình vô nghiệm")
    else:
        x = -c / b
        print("Nghiệm của phương trình là:", x)
else:
    delta = b**2 - 4*a*c
    if delta < 0:
        print("Phương trình vô nghiệm")
    elif delta == 0:
        x = -b / (2*a)
        print("Phương trình có nghiệm kép:", x)
    else:
        x1 = (-b + delta**0.5) / (2*a)
        x2 = (-b - delta**0.5) / (2*a)
        print("Phương trình có hai nghiệm phân biệt:", x1, "và", x2)

# bài 5
n = int(input("Nhap n: "))

for i in range(1, n + 1):
    print(i, end=" ")

# bài 6
n = int(input("Nhap n: "))

for i in range(2, n + 1, 2):
    print(i, end=" ")

# bài 7
n = int(input("Nhap n: "))

for i in range(1, n + 1, 3):
    print(i, end=" ")

# bài 8
n = int(input("Nhap n: "))

for i in range(2, n + 1):
    dem = 0

    for j in range(1, i + 1):
        if i % j == 0:
            dem += 1

    if dem == 2:
        print(i, end=" ")