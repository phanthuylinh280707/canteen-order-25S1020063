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


def main():
    """Vòng lặp chính của chương trình đặt món căn tin."""
    while True:
        print("\n--- HỆ THỐNG ĐẶT MÓN CĂN TIN ---")
        print("1. Xem thực đơn")
        print("0. Thoát")
        lua_chon = input("Chọn chức năng: ").strip()

        if lua_chon == "1":
            hien_thi_menu()
        elif lua_chon == "0":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng thử lại.")


if __name__ == "__main__":
    main()
