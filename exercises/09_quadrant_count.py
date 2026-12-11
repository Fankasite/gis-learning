points = [(2, 3), (-1, 5), (-3, -2), (4, -1), (6, 7), (-2, 8)]
count1 = 0
count2 = 0                                    
count3 = 0
count4 = 0                                  
for p in points:
    if p[0] > 0:
        if p[1] > 0:
            count1 += 1
        else:
            count4 += 1
    elif p[0] < 0:
        if p[1] > 0:
            count2 += 1
        else:
            count3 += 1       
print(f"第一象限: {count1} 个")
print(f"第二象限: {count2} 个")
print(f"第三象限: {count3} 个")
print(f"第四象限: {count4} 个")
# quadrant_count = {"第一象限": 0, "第二象限": 0, "第三象限": 0, "第四象限": 0}

# for x, y in points:
#     if x > 0 and y > 0:
#         quadrant_count["第一象限"] += 1
#     elif x < 0 and y > 0:
#         quadrant_count["第二象限"] += 1
#     elif x < 0 and y < 0:
#         quadrant_count["第三象限"] += 1
#     else:
#         quadrant_count["第四象限"] += 1

# for name, number in quadrant_count.items():
#     print(f"{name}: {number} 个")