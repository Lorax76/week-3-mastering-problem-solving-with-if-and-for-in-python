 #parking_meter.py
# This program calculates how much it costs to park a car
# based on the number of hours parked

print("Kia Ora, this is a parking meter") # Prints a welcome message

# Stores the number of hours the car is parked
park_time = 4

 # Shows how many hours the car is parked
print("park_time time is", park_time, "hours.")

# Sets the hourly parking rate
rate = 4

# Starts the total cost at 0
cost = 0

# Checks if the parking time is more than 3 hours
if park_time > 3:
    # Charges the first 3 hours at the full rate
    cost = rate *3

    # drop the rate by $2
    rate -= 2

    # get the remainder of the parking time
    park_time -= 3

    # add to the current cost
    cost += rate * park_time

    # Prints the final parking cost
    print("The cost of the parking is $", cost)

else: 
    # If parking time is 3 hours or less, charge the normal rate
    cost = rate * park_time

      # Prints the total parking cost
    print ("The cost of the parking is $", cost)