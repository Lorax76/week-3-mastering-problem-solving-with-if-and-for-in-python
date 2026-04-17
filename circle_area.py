import math

def calculate_circle_area(radius: float) -> float:
    return math.pi * (radius ** 2)

def main():
    try:
        # Hard-coded test value (no prompt)
        radius_input = 1.1

        radius = float(radius_input)
        if radius < 0:
            print("Error: Radius cannot be negative.")
            return

        area = calculate_circle_area(radius)
        print(f"r = {radius}")
        print(f"Area = {area}")

    except ValueError:
        print("Invalid input. Please enter a numeric value for the radius.")

if __name__ == "__main__":
    main()
 
        



    