n = int(input("nhap n "))
a = True
if n < 2:
    a = False
else:
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            a = False
            break
if a:
    print(f"{n} la so nguyen to")
else:
    print(f"{n} khong phai so nguyen to")