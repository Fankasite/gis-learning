from geo import calculate_distance

points = [(0, 0), (3, 4), (9, 4), (12, 0)]

total_distance = 0
for i in range(len(points) - 1):
    p1 = points[i]
    p2 = points[i + 1]
    total_distance += calculate_distance(p1, p2)

print(total_distance)      # 16.0