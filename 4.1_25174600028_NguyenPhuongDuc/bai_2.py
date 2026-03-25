m = int(input("nhap so nguyen duong m "))
n = int(input("nhap so nguyen duong n "))
if m < n:
    m, n = n, m
while m != n:
    hieu = m - n  
    m = hieu          
    if m < n:
        dau = m
        m = n
        n = dau

print(f"uoc chung lon nhat {m}")