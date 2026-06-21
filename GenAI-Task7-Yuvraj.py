# Task 7 - Mini Project: Export Discounted Prices

prices = {
    "Mouse": 500,
    "Keyboard": 800,
    "Monitor": 7000,
    "Pendrive": 400,
    "Camera": 5000
}

discount = float(input("Enter discount percentage: "))

with open("discount_report.txt", "w") as file:

    file.write("Product | Original Price | Discounted Price\n")
    file.write("-" * 45 + "\n")

    total_discounted = 0

    for product, price in prices.items():

        discounted_price = price - (price * discount / 100)

        total_discounted += discounted_price

        file.write(
            f"{product} | {price} | {discounted_price:.2f}\n"
        )

    average_discounted = total_discounted / len(prices)

    file.write("\n")
    file.write(f"Total Items: {len(prices)}\n")
    file.write(
        f"Average Discounted Price: {average_discounted:.2f}\n"
    )

print("\nDiscount Report")

with open("discount_report.txt", "r") as file:
    print(file.read())
