import math
x = -1
y = 1
azimuth_rad = math.atan2(y,x)
azimuth_deg = (90 - math.degrees(azimuth_rad))% 360 
# atan2 从正东逆时针量，方位角从正北顺时针量，所以要换成 90 - 角度
# %360 是把负数变正，结果跟着除数走
print(azimuth_deg)