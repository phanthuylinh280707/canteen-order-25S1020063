"""Hệ thống quản lý đặt món và bán hàng tại căn tin."""

danh_sach_mon = {
    "M01": {"ten": "Cơm sườn", "gia": 30000},
    "M02": {"ten": "Bún bò Huế", "gia": 35000},
    "M03": {"ten": "Bánh mì thịt", "gia": 20000},
    "M04": {"ten": "Trà đá", "gia": 5000},
    "M05": {"ten": "Nước ngọt", "gia": 12000},
}

gio_hang = {}


def hien_thi_menu():
    """Hiển thị danh sách món ăn hiện có tại căn tin."""
    print("\n===== THỰC ĐƠN CĂN TIN =====")
    print(f"{'Mã':<6}{'Tên món':<20}{'Giá (VNĐ)':>12}")
    print("-" * 38)
    for ma_mon, thong_tin in danh_sach_mon.items():
        print(f"{ma_mon:<6}{thong_tin['ten']:<20}{thong_tin['gia']:>12,}")
    print("=" * 38)


def them_vao_gio(ma_mon, so_luong):
    """Kiểm tra hợp lệ và thêm món ăn vào giỏ hàng."""
    ma_mon = ma_mon.strip().upper()
    if so_luong <= 0:
        return "Số lượng phải lớn hơn 0."

    if ma_mon not in danh_sach_mon:
        return f"Mã món '{ma_mon}' không tồn tại trong thực đơn."

    if ma_mon in gio_hang:
        gio_hang[ma_mon] += so_luong
    else:
        gio_hang[ma_mon] = so_luong

    ten_mon = danh_sach_mon[ma_mon]["ten"]
    return f"Đã thêm {so_luong} phần '{ten_mon}' vào giỏ hàng."


def tinh_tong_tien():
    """Tính tổng tiền các món hiện có trong giỏ hàng."""
    tong = 0
    for ma_mon, so_luong in gio_hang.items():
        tong += danh_sach_mon[ma_mon]["gia"] * so_luong
    return tong


def xem_gio_hang():
    """Hiển thị chi tiết các món ăn và tổng tiền trong giỏ hàng."""
    if not gio_hang:
        print("\nGiỏ hàng hiện đang trống.")
        return

    print("\n=============== GIỎ HÀNG CỦA BẠN ===============")
    print(f"{'Mã':<6}{'Tên món':<18}{'SL':>4}{'Đơn giá':>10}{'Thành tiền':>12}")
    print("-" * 50)
    for ma_mon, so_luong in gio_hang.items():
        mon = danh_sach_mon[ma_mon]
        thanh_tien = mon["gia"] * so_luong
        print(
            f"{ma_mon:<6}{mon['ten']:<18}{so_luong:>4}"
            f"{mon['gia']:>10,}{thanh_tien:>12,}"
        )
    print("-" * 50)
    print(f"{'TỔNG CỘNG:':<38}{tinh_tong_tien():>12,} VNĐ")
    print("=" * 50)


def thanh_toan(tien_khach_dua):
    """Xử lý thanh toán, tính tiền thừa, in hóa đơn và làm trống giỏ hàng."""
    if not gio_hang:
        return "Giỏ hàng trống, không thể thanh toán."

    tong_tien = tinh_tong_tien()
    if tien_khach_dua < tong_tien:
        thieu = tong_tien - tien_khach_dua
        return f"Số tiền không đủ. Còn thiếu {thieu:,} VNĐ."

    tien_thua = tien_khach_dua - tong_tien
    print("\n================ HÓA ĐƠN THANH TOÁN ================")
    xem_gio_hang()
    print(f"Tiền khách đưa : {tien_khach_dua:,} VNĐ")
    print(f"Tiền thừa      : {tien_thua:,} VNĐ")
    print("====================================================")

    gio_hang.clear()
    return "Thanh toán thành công! Cảm ơn quý khách."


def main():
    """Vòng lặp chính của chương trình đặt món căn tin."""
    while True:
        print("\n--- HỆ THỐNG ĐẶT MÓN CĂN TIN ---")
        print("1. Xem thực đơn")
        print("2. Thêm món vào giỏ hàng")
        print("3. Xem giỏ hàng")
        print("4. Thanh toán")
        print("0. Thoát")
        lua_chon = input("Chọn chức năng: ").strip()

        if lua_chon == "1":
            hien_thi_menu()
        elif lua_chon == "2":
            hien_thi_menu()
            ma_mon = input("Nhập mã món muốn đặt: ").strip()
            try:
                so_luong = int(input("Nhập số lượng: ").strip())
            except ValueError:
                print("Số lượng phải là số nguyên hợp lệ.")
                continue
            print(them_vao_gio(ma_mon, so_luong))
        elif lua_chon == "3":
            xem_gio_hang()
        elif lua_chon == "4":
            if not gio_hang:
                print("Giỏ hàng trống, vui lòng thêm món trước khi thanh toán.")
                continue
            xem_gio_hang()
            try:
                tien_khach_dua = int(input("Nhập số tiền khách đưa (VNĐ): ").strip())
            except ValueError:
                print("Số tiền phải là số nguyên hợp lệ.")
                continue
            print(thanh_toan(tien_khach_dua))
        elif lua_chon == "0":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng thử lại.")


if __name__ == "__main__":
    main()
