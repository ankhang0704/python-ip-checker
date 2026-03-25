import pandas as pd
import os
import platform
import subprocess
import re  # Thư viện để lọc chuỗi chuyên nghiệp

def clean_ip(raw_ip):
    """
    Hàm này sẽ trích xuất đúng địa chỉ IP từ chuỗi rác.
    Ví dụ: '192.168.1.89:80 (44)' -> '192.168.1.89'
    """
    # Tìm kiếm định dạng x.x.x.x trong chuỗi
    ip_pattern = r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'
    match = re.search(ip_pattern, str(raw_ip))
    if match:
        return match.group(1) # Trả về đúng cụm IP tìm thấy
    return str(raw_ip).strip() # Nếu không tìm thấy thì trả về chuỗi gốc đã xóa khoảng trắng

def ping_ip(ip):
    param = "-n" if platform.system().lower() == "windows" else "-c"
    try:
        # Gửi 4 gói tin, chờ 1000ms mỗi gói
        result = subprocess.run(
            ['ping', param, '4', '-w', '1000', str(ip)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        return result.returncode == 0
    except:
        return False

def run_ping_process():
    file_path = "danh_sach_ip.xlsx" 
    
    if not os.path.exists(file_path):
        print(f"\n[!] Khong tim thay file {file_path}!")
        return

    try:
        df = pd.read_excel(file_path, header=None)
        
        print(f"\n{'STT':<5} | {'Ten':<20} | {'IP Goc':<25} | {'Ket qua'}")
        print("-" * 75)
        
        failed_list = []

        for index, row in df.iterrows():
            try:
                if len(row) < 3: continue

                val_stt = str(row.iloc[0])
                val_ten = str(row.iloc[1])
                raw_ip = str(row.iloc[2]) # IP chưa xử lý

                # Bỏ qua dòng tiêu đề
                if "IP" in raw_ip.upper() or "STT" in val_stt.upper() or raw_ip == "nan" or raw_ip == "":
                    continue

                # LỌC IP Ở ĐÂY
                valid_ip = clean_ip(raw_ip)

                print(f"Dang check {valid_ip}...", end="\r")

                if ping_ip(valid_ip):
                    status = "OK"
                else:
                    status = "FAILED"
                    failed_list.append(f"{val_ten} ({raw_ip} -> {valid_ip})")
                
                # In ra màn hình: Tên | IP Gốc (để bạn đối chiếu) | Kết quả
                print(f"{val_stt:<5} | {val_ten:<20} | {raw_ip:<25} | {status}")

            except Exception as e_row:
                print(f"Loi tai dong {index + 1}: {e_row}")

        print("-" * 75)
        if failed_list:
            print(f"KET QUA: Co {len(failed_list)} thiet bi KHONG PING DUOC:")
            for item in failed_list:
                print(f" X {item}")
        else:
            print("KET QUA: TAT CA DEU HOAT DONG TOT!")
            
    except Exception as e:
        print(f"Loi He Thong: {e}")

def main():
    while True:
        os.system('cls' if platform.system().lower() == 'windows' else 'clear')
        print("===============================================================")
        print("      CHUONG TRINH PING IP (DA CO BO LOC PORT/KI TU LA)        ")
        print("===============================================================")
        
        run_ping_process()
        
        print("\n" + "="*63)
        print("Chon hanh dong:")
        print("[R] - Bam 'R' de QUET LAI file")
        print("[ANY] - Bam phim bat ky khac de THOAT")
        
        choice = input("\nNhap lua chon: ").strip().lower()
        if choice != 'r':
            break

if __name__ == "__main__":
    main()