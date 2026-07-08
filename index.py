import subprocess

items = {
    "9781407167008": {"name": "Barmy British Empire", "price": 5.99},
    "9781909489431": {"name": "The Kill Order", "price": 9.99, "state": "unlocked"},
    "9781406360257": {"name": "Alex Rider - Snakehead", "price": 8.99, "state": "locked"},
    "9781405289788": {"name": "Mr Rude", "price": 9781405289788, "state": "locked"},
    "": {"name": "Mouse", "price": 1500, "state": "unlocked"},
    "": {"name": "Cream", "price": 100, "state": "unlocked"},
    "": {"name": "iPad", "price": 10000, "state": "locked"},
}

total_bill = 0
bill = []

# Scan items
while True:
    value = input("Scan your BarCode (100 to finish): ")

    if value == "100":
        print("Shopping Done")
        break

    if value in items:
        item = items[value]
        print(f"Item: {item['name']}  Price: £{item['price']}")
        total_bill += item["price"]
        bill.append(item)
    else:
        print("Item Not Found")

# Show receipt
print("\n----------- RECEIPT -----------")
for i, item in enumerate(bill):
    print(f"{i+1}. {item['name']} - £{item['price']}")

print("-------------------------------")
print(f"Total: £{total_bill}")

# Check for locked items
locked_items = [item for item in bill if item.get("state") == "locked"]

if locked_items:

    print("\n⚠ One or more items are locked.")
    print("Waiting for staff approval...")

    ps_script = r'''
$pin = Read-Host "Enter Staff PIN" -AsSecureString
$ptr = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($pin)
$plain = [Runtime.InteropServices.Marshal]::PtrToStringAuto($ptr)

if ($plain -eq "1010") {
    exit 0
}
else {
    exit 1
}
'''

    result = subprocess.run(
        ["powershell.exe", "-NoProfile", "-Command", ps_script],
        creationflags=subprocess.CREATE_NEW_CONSOLE
    )

    if result.returncode == 0:
        for item in locked_items:
            item["state"] = "unlocked"

        print("\n✅ Staff approval successful.")
    else:
        print("\n❌ Incorrect PIN.")
        print("Payment Cancelled.")
        exit()

else:
    pass  # Do nothing...

print("\nAll items approved.")
print(f"Payment Accepted - Please Pay £{total_bill}")
print("Thank you for shopping!")

