xA, yA = map(float, input().split())
xB, yB = map(float, input().split())

xR = xA + yA * (xB - xA) / (yA + yB)
yR = 0.0

print(f"{xR:.10f} {yR:.10f}")