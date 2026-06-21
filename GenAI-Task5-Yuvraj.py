# Task 5 - Create Product Info File

with open("products.txt", "w") as file:

    for i in range(3):
        product = input("Enter product name: ")
        price = input("Enter price: ")

        file.write(product + " | " + price + "\n")

print("\nProduct Details")

with open("products.txt", "r") as file:

    for line in file:
        print(line.strip())
