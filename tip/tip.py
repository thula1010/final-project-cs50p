dollars = input("How much was the meal? ")
x = float(dollars.lstrip("$"))
tip = input("What percentage would you like to tip?  ")
y = float(tip.rstrip("%"))
z = x*y/100
print(f"Leave ${z:.2f}")
