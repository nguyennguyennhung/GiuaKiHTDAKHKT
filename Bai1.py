danh_sach_ten = []
danh_sach_diem = []
while True:
    ten = input(" Nhập tên sinh viên ( nhập 0 nếu xong ): ")
    if ten == "0":
        break
    
    diem = float(input(" Nhập điểm sinh viên: "))
    danh_sach_ten.append(ten)
    danh_sach_diem.append(diem)
    print (f" Đã lưu tên sinh viên {ten} và điểm {diem} vào danh sách")
    
if len(danh_sach_ten)==0: 
    print(" Không có thông tin nào được nhập")
else:
    tong_diem = sum(danh_sach_diem)
    so_sv= len(danh_sach_ten)
    diem_trung_binh = tong_diem/so_sv
    diem_cao_nhat = max(danh_sach_diem)
    locate = danh_sach_diem.index(diem_cao_nhat)
    ten_sv_cao_nhat = danh_sach_ten[locate]
    print(f"Số sinh viên: {so_sv}")
    print(f" Điểm trung bình của lớp là: {diem_trung_binh}")
    print(f" Điểm cao nhất là: {diem_cao_nhat} của sinh viên {ten_sv_cao_nhat}")
    
with open("danh_sach_sinh_vien.txt", "w", encoding="utf-8") as file:
    for i in range(so_sv):
        dong = f"{danh_sach_ten[i]} - {danh_sach_diem[i]}\n"
        file.write(dong)
    print(" Đã lưu danh sách sinh viên vào file danh_sach_sinh_vien.txt")