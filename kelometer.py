import sys

def km_to_miles(km):
    return km * 0.621371

def miles_to_km(miles):
    return miles * 1.60934

def main():
    if len(sys.argv) > 2:
        km = float(sys.argv[1])
        miles = float(sys.argv[2])
    else:
        km = float(input("Enter kilometers: "))
        miles = float(input("Enter miles: "))
    print("Kilometers to Miles:", round(km_to_miles(km), 5))
    print("Miles to Kilometers:", round(miles_to_km(miles), 5))

if __name__== "_main_":
    main()