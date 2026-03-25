n = int(input("nhap so nguyen duong n "))
if n > 0:
    print(f"cac so n {n} đến {n**2} ")
    for i in range(n, n**2 + 1):
        print(i, end=" ")
else:
    print("loi")