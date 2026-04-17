# example8_calendar.py
# This program shows how to use the calendar module in Python
# to display a calendar for a specific month and year

# Imports the 'calendar' module
import calendar

#  Asks the user to type in a year and converts it to a number
y = int(input("Input the year : "))

 # Asks the user to type in a month and converts it to a number
m = int(input("Input the month : "))

# Displays the calendar for the chosen year and month
print(calendar.month(y,m))