danh_sach_loi = []

while True:
    ma = input("Nhập mã sản phẩm ( nhập 0 để kết thúc ): ")
    if ma == "0":
        break
    danh_sach_loi.append(ma)
    print(f"Đã lưu mã sản phẩm {ma} vào danh sách")
if len(danh_sach_loi) == 0:
    print("Bạn chưa nhập mã sp, xin hãy nhập mã")
else:
    print("Danh sách mã sản phẩm đã nhập:")
    for ma in danh_sach_loi:
        print (f"{ma}")

def chuan_hoa(ma_sp):
    return ma_sp.strip().upper()

danh_sach_chuan=[]
for ma in danh_sach_loi:
     ma_moi = chuan_hoa(ma)
     danh_sach_chuan.append(ma_moi)


print ("Danh sách mã sản phẩm sau khi chỉnh lại:")    
for ma in danh_sach_chuan:
    print(f"{ma}")
    
danh_sach_chuan.sort(reverse = True)
print("Danh sách mã sản phẩm sau khi sắp xếp giảm dần:")
for ma in danh_sach_chuan:
    print(f"{ma}")