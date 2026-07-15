print("Welcome to Inventory List Analyzer!")

items = []

# Input
while True:
    name = input("\nEnter item name: ")
    category = input("Enter category: ")
    quantity = int(input("Enter quantity: "))

    items.append((name, category, quantity))

    choice = input("\nDo you want to add more items? (y/n): ").lower()
    if choice == "n":
        break

print("\n========== INVENTORY SUMMARY ==========\n")

# Total Different Items
print("Total Different Items:", len(items))
print("Explanation: You entered", len(items), "different items:", end=" ")

for i in range(len(items)):
    if i == len(items) - 1:
        print(items[i][0])
    else:
        print(items[i][0], end=", ")

# Total Quantity
quantities = [item[2] for item in items]
total = sum(quantities)

print("\nTotal Quantity in Stock:", total)
print("Explanation: Sum of all quantities =", total)

# Average Quantity
average = total / len(items)
print("\nAverage Quantity per Item:", average)
print("Explanation: Average =", total, "total /", len(items), "items")

# Most Stocked Item
most = max(items, key=lambda x: x[2])
print("\nMost Stocked Item:", most[0], "(", most[2], "units)")
print("Explanation:", most[0], "has the highest quantity among all items.")

# Least Stocked Item
least = min(items, key=lambda x: x[2])
print("\nLeast Stocked Item:", least[0], "(", least[2], "units)")
print("Explanation:", least[0], "has the lowest quantity.")

print("\n---------------------------------------")

# Unique Categories
categories = set()

for item in items:
    categories.add(item[1].lower())

print("\nUnique Categories in Inventory:", categories)
print("Explanation: Categories are taken from user input and converted to lowercase.")
print("No duplicates are shown here.")

print("\n---------------------------------------")

# Sort Items by Quantity (Descending)
sorted_items = sorted(items, key=lambda x: x[2], reverse=True)

print("\n📦 Items Sorted by Quantity (High to Low):\n")

for i in range(len(sorted_items)):
    print(i + 1, ".", sorted_items[i][0], "-", sorted_items[i][2], "units", sep="")

print("\nExplanation: Items are sorted using the quantity field from highest to lowest.")

print("\n---------------------------------------")

# Categories Alphabetically
sorted_categories = sorted(categories)

print("\n📁 Categories in Alphabetical Order:\n")

for i in range(len(sorted_categories)):
    print(i + 1, ".", sorted_categories[i], sep=" ")

print("\nExplanation: The set of unique categories was sorted alphabetically for display.")

print("\n========== END OF REPORT ==========")