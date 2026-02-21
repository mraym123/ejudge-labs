import math

# Input
R = float(input())
xA, yA = map(float, input().split())
xB, yB = map(float, input().split())

# Vector from A to B
dx = xB - xA
dy = yB - yA

# Quadratic coefficients for line-circle intersection
a = dx*dx + dy*dy
b = 2*(dx*xA + dy*yA)
c = xA*xA + yA*yA - R*R

discriminant = b*b - 4*a*c

def segment_intersects_circle():
    """Check if segment AB intersects circle at origin"""
    if discriminant < 0:
        return False
    sqrt_disc = math.sqrt(discriminant)
    t1 = (-b - sqrt_disc) / (2*a)
    t2 = (-b + sqrt_disc) / (2*a)
    # If either t in [0,1], segment intersects
    return (0 <= t1 <= 1) or (0 <= t2 <= 1)

# Distance from center
dA = math.hypot(xA, yA)
dB = math.hypot(xB, yB)

if not segment_intersects_circle():
    # Shortest path is straight line
    path_len = math.hypot(dx, dy)
else:
    # Tangent lengths from points A and B
    L1 = math.sqrt(dA*dA - R*R)
    L2 = math.sqrt(dB*dB - R*R)
    
    # Angle from center to points
    angleA = math.atan2(yA, xA)
    angleB = math.atan2(yB, xB)
    
    # Angle to tangent points
    thetaA = math.acos(R / dA)
    thetaB = math.acos(R / dB)
    
    # Shortest arc along circle
    # Consider both clockwise and counterclockwise
    delta1 = abs((angleB - thetaB) - (angleA + thetaA))
    delta2 = abs((angleB + thetaB) - (angleA - thetaA))
    delta = min(delta1, delta2)
    if delta > math.pi:
        delta = 2*math.pi - delta
    
    arc_len = R * delta
    path_len = L1 + L2 + arc_len

print(f"{path_len:.10f}")