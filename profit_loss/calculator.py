# Simple Profit and Loss Calculator
cp = float(input("Enter Cost Price: "))
sp = float(input("Enter Selling Price: "))

if sp > cp:
	print(f"Profit: {sp - cp:.2f}")
elif cp > sp:
	print(f"Loss: {cp - sp:.2f}")
else:
	print("No Profit, No Loss")
