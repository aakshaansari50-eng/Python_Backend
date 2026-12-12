menu = [
    ("Pizza", 250),
    ("Burger", 120),
    ("Sandwich", 100),
    ("Pasta", 180),
    ("Fries", 80),
    ("Cold Coffee", 90)
]

cart = []

print("----- MENU -----")

for i in range(len(menu)):
    print(i+1, menu[i][0], menu[i][1])

while True:
    choice = input("Enter item number or done: ")

    if choice == "done":
        break

    choice = int(choice)

    if choice >= 1 and choice <= 6:
        cart.append(menu[choice-1])
        print("Item added")
    else:
        print("Invalid choice")


def calculate_total(cart):
    total = 0

    for i in cart:
        total = total + i[1]

    return total


total = calculate_total(cart)

if total > 600:
    gst_rate = 18
elif total > 300:
    gst_rate = 5
else:
    gst_rate = 0

gst = total * gst_rate / 100
final = total + gst

print("\n----- ORDER SUMMARY -----")

for i in cart:
    print(i[0], "- Rs.", i[1])

print("Base Total:", total)
print("GST Rate:", gst_rate, "%")
print("GST Amount:", gst)
print("Final Payable Amount:", final)