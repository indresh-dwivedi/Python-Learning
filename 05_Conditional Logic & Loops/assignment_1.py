# Electricity Units Input

units = int(input("Enter electricity units: "))

if units < 0:
    print("Invalid units")
elif units <= 100:
    rate = units * 5
elif units >= 101 and units <= 300:
    rate = units * 7
else:
    rate = units * 10

print(f"Electricity Bill: R{rate}")
