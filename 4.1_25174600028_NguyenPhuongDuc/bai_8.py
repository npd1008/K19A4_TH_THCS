for num in range(2, 1001):
    kiem_tra = True
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            check = False
            break
    if kiem_tra:
        print(num, end=" ")
print("cac so nguyen to tu 1 den 1000 la:")