# imports the calendar module 
import calendar

year = int(input("Enter year: "))
month = int(input("Enter month (1-12): "))

# Generates the calendar for the given month and year.
print("\n", calendar.month(year, month))