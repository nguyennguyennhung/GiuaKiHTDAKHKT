import matplotlib.pyplot as plt

luong_mua = {'Tháng 1': 45.5,'Tháng 2': 112.0,'Tháng 3': 89.5}

ds_thang = list(luong_mua.keys())
ds_mua = list(luong_mua.values())

tong_mua = sum(ds_mua)

mua_it_nhat = min(ds_mua)
vi_tri = ds_mua.index(mua_it_nhat)
thang_it_nhat = ds_thang[vi_tri]

print(" Phân tích lượng mưa quý 1: ")
for thang, mua in luong_mua.items():
    print(f" {thang}: {mua} mm")
print(f" Tổng lượng mưa quý 1: {tong_mua} mm")
print(f" Tháng có lượng mưa ít nhất: {thang_it_nhat} với {mua_it_nhat} mm")

plt.figure(figsize=(8, 5))
plt.plot(ds_thang, ds_mua, color = 'blue', linewidth =2, marker = 'o', markersize = 8  )
for i in range(len(ds_thang)):
    plt.text(ds_thang[i], ds_mua[i]+3, f"{ds_mua[i]} mm", ha='center', fontsize = 10)
    
plt.title("Rainfall Analysis - Quarter 1", fontsize=14, fontweight='bold')
plt.xlabel("Month", fontsize=12)
plt.ylabel("Rainfall (mm)", fontsize=12)

plt.grid(True, linestyle='--', alpha=0.5)   
plt.tight_layout()                          

plt.savefig("bieu_do_luong_mua.png")
print(" Đã lưu biểu đồ vào file bieu_do_luong_mua.png")

plt.show()