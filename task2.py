import numpy as np

# Product Dataset
products = " Laptop,Mobile,Tablet,TV,Watch "

# String Methods
products = products.strip()
product_list = products.split(",")

print("===== AMAZON PRODUCT SALES ANALYZER =====\n")

# String Slicing
print("First Product:", product_list[0][:3])
print("Last Product:", product_list[-1][-3:])

# String Methods
print("\nUpper Case Products:")
for p in product_list:
    print(p.upper())

print("\nLower Case Products:")
for p in product_list:
    print(p.lower())

print("\nReplace Example:")
print(products.replace("TV", "Smart TV"))

# Product Prices (You can change)
prices = np.array([55000, 25000, 18000, 45000, 5000])

# Sales Quantity
sales_qty = np.array([10, 20, 15, 8, 25])

# Total Sales
sales = prices * sales_qty

print("\n===== SALES REPORT =====")
for product, price, qty, total in zip(product_list, prices, sales_qty, sales):
    print(
        f"Product: {product:8} | Price: ₹{price:6} | Qty Sold: {qty:2} | Total Sales: ₹{total}"
    )

# Aggregation Functions
print("\n===== SALES STATISTICS =====")
print(f"Total Revenue      : ₹{np.sum(sales)}")
print(f"Average Sales      : ₹{np.mean(sales):.2f}")
print(f"Median Sales       : ₹{np.median(sales):.2f}")
print(f"Standard Deviation : ₹{np.std(sales):.2f}")

# Highest and Lowest Sales
max_index = np.argmax(sales)
min_index = np.argmin(sales)

print(f"\nBest Selling Product : {product_list[max_index]} (₹{sales[max_index]})")
print(f"Lowest Selling Product : {product_list[min_index]} (₹{sales[min_index]})")
