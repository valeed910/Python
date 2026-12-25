print("===== Unit Converter =====")
print("1. Kilometers to Miles")
print("2. Miles to Kilometers")

choice = input("Enter your choice (1/2): ")

if choice == "1":
    km = float(input("Enter distance in kilometers: "))
    miles = km * 0.621371
    print("Distance in miles:", round(miles, 2))

elif choice == "2":
    miles = float(input("Enter distance in miles: "))
    km = miles / 0.621371
    print("Distance in kilometers:", round(km, 2))

else:
    print("Invalid choice!")