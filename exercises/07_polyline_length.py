import math
points = [(0, 0), (3, 4), (9, 4), (12, 0)]
total_distance = 0
for i in range(len(points) - 1):
    p1 = points[i]
    p2 = points[i + 1] 
    distance = math.dist(p1,p2)  
    total_distance += distance
print(total_distance)