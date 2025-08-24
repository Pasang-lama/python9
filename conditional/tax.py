monthly = int(input("Enter your monthly sallary: "))
yearly = monthly * 12

if yearly <= 250000:
    print("No tax is applicable")
elif yearly <= 500000:
    taxt_amt = 250000 * 0 + (yearly - 250000) * 0.05
    print(f"Your tax amount is {taxt_amt}")
elif yearly <=750000:
    taxt_amt = 250000 * 0 + 250000 * 0.05 + (yearly - 500000) * 0.10
    print(f"Your tax amount is {taxt_amt}")
elif yearly <= 1000000:
    taxt_amt = 250000 * 0 + 250000 * 0.05 + 250000 * 0.1 + (yearly - 750000) * 0.15
    print(f"Your tax amount is {taxt_amt}")
else:
    taxt_amt = 250000 * 0 + 250000 * 0.05 + 250000 * 0.10 + 250000 * 0.15 + (yearly - 1000000) * 0.20
    print(f"Your tax amount is {taxt_amt}")