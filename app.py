GIA_TRANG = 1600
TRANG_TOI_DA = 20
giay_con = 30
hang_doi = []  # mỗi lệnh in: {"ma_sv": ..., "so_trang": ...}, theo thứ tự gửi

def gui_lenh_in(ma_sv, so_trang):
    if so_trang < 1 or so_trang > TRANG_TOI_DA:
        return False
    for lenh in hang_doi:
        if lenh["ma_sv"] == ma_sv:
            return False
    hang_doi.append({"ma_sv": ma_sv, "so_trang": so_trang})
    return True

def xem_hang_doi():
    tong_trang = 0
    for stt, lenh in enumerate(hang_doi, start=1):
        print(f"{stt}. Mã SV: {lenh['ma_sv']} - Số trang: {lenh['so_trang']}")
        tong_trang += lenh["so_trang"]
    return tong_trang

def in_tiep():
    pass

if __name__ == "__main__":
    print("Hàng đợi in phòng máy")
    print("Gửi lệnh hợp lệ SV01 (10 trang):", gui_lenh_in("25S1020117", 10))
    print("Gửi trùng SV01:", gui_lenh_in("25S1020117", 5))
    print("Gửi vượt quá số trang (25):", gui_lenh_in("SV02", 25))
    print("Gửi số trang bằng 0:", gui_lenh_in("SV02", 0))