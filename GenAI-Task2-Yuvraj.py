# Task 2 - Read File in Different Ways

print("Using read()")
with open("sales_data.txt", "r") as file:
    print(file.read())

print("\nUsing readline()")
with open("sales_data.txt", "r") as file:
    print(file.readline().strip())

print("\nUsing readlines()")

with open("sales_data.txt", "r") as file:
    lines = file.readlines()

sales = []

for line in lines:
    sales.append(int(line.strip()))

print(sales)
