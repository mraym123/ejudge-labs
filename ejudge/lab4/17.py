import math

R = float(input())
x1, y1 = map(float, input().split())
x2, y2 = map(float, input().split())

dx = x2 - x1
dy = y2 - y1
dr2 = dx*dx + dy*dy
D = dx*x1 + dy*y1
F = x1*x1 + y1*y1 - R*R

# Quadratic coefficients: at^2 + bt + c = 0
a = dr2
b = 2*D
c = F

discriminant = b*b - 4*a*c

if discriminant < 0:
    # No intersection
    length_inside = 0.0
else:
    sqrt_disc = math.sqrt(discriminant)
    t1 = (-b - sqrt_disc) / (2*a)
    t2 = (-b + sqrt_disc) / (2*a)
    
    # Clamp t to [0,1]
    t_low = max(0, min(t1, t2))
    t_high = min(1, max(t1, t2))
    
    if t_low > t_high:
        length_inside = 0.0
    else:
        seg_len = math.hypot(dx, dy)
        length_inside = (t_high - t_low) * seg_len

print(f"{length_inside:.10f}")