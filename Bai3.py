def tinh_tien_dien(kWh):
    if kWh <= 50:
        tien = kWh*1600
    elif 51 <= kWh <= 100:
        tien = 50*1600 + (kWh-50)*2000
    else: 
        tien = 50*1600 + 50*2000 + (kWh-100)*2500
    return tien

print(" Máy tính tiền điện hàng tháng")

while True: 
    try: 
        kWh = float(input(" Nhập số kWh tiêu thụ ( nhập 0 để kết thúc ): "))
        if kWh < 0:
            print("Số tiền không hợp lệ, xin hãy nhập lại")
            continue
        tien = tinh_tien_dien(kWh)
    
    
        if kWh <= 50: 
            print(f"Bạn đã sử dụng {kWh} kWh, thuộc mức giá 1600 VND/kWh")
        elif 51 <= kWh <= 100:
            print(f"Bạn đã sử dụng {kWh} kWh, thuộc mức giá 2000 VND/kWh")
        else:
            print(f"Bạn đã sử dụng {kWh} kWh, thuộc mức giá 2500 VND/kWh")

        print(f"Tổng tiền điện: {tien} VND")
        print("Cảm ơn đã sử dụng!")
    
    except ValueError:
        print("Số kWh không hợp lệ, xin hãy nhập lại")  
    
    