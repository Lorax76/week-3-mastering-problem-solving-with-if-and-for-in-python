# Triangle Area Calculator(base = k, height = j)
# Assertions: #1) If k = 6 and j = 9,area should be 27.0
# 2) If k = 9.5 and j = 4 area should be 19.0

def triangle_area(k,j):
    return 0.5 * k * j

def main():
    print("Triangle Area Calculator")
    k = float(input("Enter base k:"))
    j = float (input("Enter height j:"))

    area = triangle_area(k, j)

    print("Area:", area)

if __name__ == "__main__":
    main()