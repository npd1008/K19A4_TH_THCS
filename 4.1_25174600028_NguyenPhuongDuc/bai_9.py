id_chuan = "admin"
mk_chuan = "12345"

while True:
    user_id = input("nhap ")
    matkhau = input("nhap ")
    
    if user_id == id_chuan and matkhau == mk_chuan:
        print("thanh cong")
        break
    else:
        print("sai")