import sys
import os

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
print(">>> Connect to PSSE")

# !!! THAY ĐỔI 2 ĐƯỜNG DẪN DƯỚI ĐÂY CHO ĐÚNG VỚI MÁY CỦA BẠN !!!
# Đường dẫn này trỏ đến thư mục chứa các module Python của PSS/E (ví dụ: PSSPY311 cho Python 3.11)
PSSE_PYTHON_PATH = r'C:\Program Files\PTI\PSSE36\36.1\PSSPY311'
# Đường dẫn này trỏ đến thư mục chứa các file thư viện (.dll) của PSS/E
PSSE_BIN_PATH = r'C:\Program Files\PTI\PSSE36\36.1\PSSBIN'

print(f">>> Connect to PSSE: Đường dẫn PSS/E Python: {PSSE_PYTHON_PATH}")
print(f">>> Connect to PSSE: Đường dẫn PSS/E BIN: {PSSE_BIN_PATH}")

sys.path.append(PSSE_PYTHON_PATH)
os.environ['PATH'] = PSSE_BIN_PATH + ';' + os.environ['PATH']
print(">>> Connect to PSSE: Đã thiết lập xong biến môi trường cho PSS/E.")

print(">>> Connect to PSSE: Chuẩn bị nạp các module PSS/E...")
try:
    import psse3601
    import psspy
    import redirect
    print(">>> Connect to PSSE: Import các module PSS/E THÀNH CÔNG.")
except ImportError as e:
    print(f"!!! LỖI NGHIÊM TRỌNG: Không thể import các module PSS/E. Lý do: {e}")
    sys.exit()
import redirect