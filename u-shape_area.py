# U-shape Area
# Assertions:
# 1) If s = 30, g = 13, q = 9, w = 5 → area = (30*13) - (9*5) = 390 - 45 = 345
# 2) If s = 24, g = 8, q = 6, w = 2 → area = (24*8) - (6*2) = 192 - 12 = 180
# Formula:
# area = (outer rectangle: s * g) - (inner cut-out: q * w)

def main():
    s = float(input("Enter outer width s: "))
    g = float(input("Enter outer height g: "))
    q = float(input("Enter inner width q: "))
    w = float(input("Enter inner height w: "))

    area = (s * g) - (q * w)
    print("Area:", area)

main()
