import random
luat = {"Búa": "Kéo", "Kéo": "Bao", "Bao": "Búa"}
chon = {"1": "Búa", "2": "Kéo", "3": "Bao"}
print(" Trò chơi Búa Kéo Bao!")

while True:
    try: 
        so_hiep = int(input(" Nhập số hiệp muốn chơi ( nhập 0 để kết thúc ): "))
        if so_hiep <= 0:
            print(" Số hiệp không hợp lệ, xin hãy nhập số lớn hơn 0")
            continue
        break
    except ValueError:
        print(" Số hiệp không hợp lệ, xin hãy nhập lại")
thang = 0
thua = 0
hoa = 0
for hiep in range(1, so_hiep + 1):
    print(f" Hiệp: {hiep}/{so_hiep}")
    print("1: Búa, 2: Kéo, 3: Bao")
    while True:
        lua_chon = input(" Nhập lựa chọn của bạn (1, 2, 3): ")
        if lua_chon in chon:
            break
        else:
            print(" Lựa chọn không hợp lệ, xin hãy nhập lại")
    nguoi_choi = chon[lua_chon]
    may = random.choice(["Búa", "Kéo", "Bao"])
    
    print(f" Bạn chọn: {nguoi_choi}, Máy chọn: {may}")
    
    if nguoi_choi == may:
        print(" Kết quả: Hòa!")
        hoa += 1    
    elif luat[nguoi_choi] == may:
        print(" Kết quả: Bạn thắng!")
        thang += 1
    else:
        print(" Kết quả: Bạn thua!")
        thua += 1
    
    print (f" Tỷ số hiện tại: Thắng {thang} - Thua {thua} - Hòa {hoa}")
    
    print("Kết thúc trận đấu: ")
    print(f" Tổng số hiệp đã chơi: {so_hiep}")
    print(f" Số hiệp thắng: {thang}")
    print(f" Số hiệp thua: {thua}")
    print(f" Số hiệp hòa: {hoa}")
    
    with open("ket_qua_bua_keo_bao.txt", "w", encoding="utf-8") as file:
        file.write(f"Tổng số hiệp đã chơi: {so_hiep}\n")
        file.write(f"Số hiệp thắng: {thang}\n")
        file.write(f"Số hiệp thua: {thua}\n")
        file.write(f"Số hiệp hòa: {hoa}\n")
        
    print(" Đã lưu kết quả vào file ket_qua_bua_keo_bao.txt")