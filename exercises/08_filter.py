points = [(2, 3), (12, 5), (-1, 4), (8, 8), (9, 1)]
# 测区：x 在 0~10 之间，y 也在 0~10 之间
count = 0
for p in points:
    if 0 <= p[0] <= 10 and 0 <= p[1] <= 10:
        count += 1
        print(f"{p} 在测区内")
        
print(f"一共 {count} 个点")
