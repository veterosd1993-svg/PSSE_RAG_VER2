import os
# Gọi module sys   
import sys
 # Gọi module math
import math
#Cài đặt đường dẫn đến thư mục chứa những module được sử dụng trong PSS
sys_path_PSSE=r'C:\Program Files (x86)\PTI\PSSE34\PSSPY27'  
sys.path.append(sys_path_PSSE)
os_path_PSSE=r'C:\Program Files (x86)\PTI\PSSE34\PSSBIN'  
os.environ['PATH'] += ';' + os_path_PSSE
# Gọi module psspy
import psspy 
psspy.throwPsseExceptions = True
import redirect
redirect.psse2py()
psspy.psseinit(100)
psspy.case(r'C:\Users\veter_000\Desktop\Dao tao Hoi An\htdA3.sav')
###########################################################
# Cho id của bussystem cần tạo là 0
sid = 0
# Sử dụng điện áp  định mức
usekv = 1
# Các nút ở khu vực 301 chỉ có điện áp từ 110kV trở xuống, do vậy lấy điện áp định mức nhỏ nhất của subsytem là 110 thì sẽ lấy được tất cả các nút 110kV và loại những nút dưới 100kV
basekv = [110, 500.]
# Không tạo subsytem theo AREA
numarea = 0
areas = []
# Không tạo subsytem theo BUS
numbus = 0
buses = []
# Không tạo subsytem theo OWNER
numowner = 0
owners = []
# subsystem có 1 ZONE
numzone = 1
# ZONE 301
zone = [301]
# Tạo subsytem
ierr = psspy.bsys(sid, usekv , basekv , numarea, areas, numbus, buses, numowner, owners, numzone, zone)
# Lấy số nút của các nút trong subsystem
ierr, iarray = psspy.abusint(sid = 0, flag = 2, string = 'NUMBER')
# Lấy điện áp thực của các nút trong subsystem

ierr, rarray_1 = psspy.abusreal(sid = 0, flag = 2, string= 'KV')
# Lấy góc pha của các nút trong subsystem
ierr, rarray_2 = psspy.abusreal(sid = 0, flag = 2, string= 'ANGLED')
#In kết quả 
print ('So nut:'), zip(iarray)
print ('Dien ap:'), zip(rarray_1)
print ('Goc pha:'), zip(rarray_2)
