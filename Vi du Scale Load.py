# Gọi module os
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
# Gọi module redirect
import redirect 
# Thực thi các tác vụ của chương trình PSS/E trực tiếp trên python
redirect.psse2py() 
# Khởi tạo Work Case 10000 nút
psspy.psseinit(10000) 
# Gọi Work Case để làm việc
psspy.case(r'C:\Users\veter_000\Desktop\Dao tao Hoi An\htdA3.sav')
# Lấy phụ tải khu vực
iar = input('Nhap khu vuc muon scale tai: ')
ierr, a = psspy.zndat(iar , string = 'LOADLD')
# In ra màn hình phụ tải tính Quảng Ngãi trước khi thay đổi
print ('Phu Tai ban dau la:'),a.real
# Tạo một subsystem gồm 1 zone 705
psspy.bsys(0,0,[0.0, 500.],0,[],0,[],0,[],1,[iar])
P_scale = input('Nhap vao gia tri phu tai: ')
# Scal tai
_f = psspy.getdefaultreal() 
psspy.scal_2(0,0,1,[0,0,0,0,0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0])
psspy.scal_2(0,1,2,[1,1,0,1,0],[ P_scale,_f,0.0,-.0,0.0,-.0,_f])
# Lấy phụ tải tỉnh Quảng Ngãi sau khi thay đổi
ierr, b = psspy.zndat(iar, string = 'LOADLD')
# Lưu file 
psspy.save ("*")
# In ra màn hình phụ tải tính Quảng Ngãi sau khi thay đổi
print ('Phu Tai sau khi thay doi la:'),b.real

