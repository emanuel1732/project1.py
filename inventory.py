#Display menu
def display_menu():
    print("______________________Available options______________________")
    print("Add a new product")
    print("View all available products")
    print("View all available products")
    print("Update product details")
    print("Delete a product")
    print("Record incoming stock")
    print("Record sold products and automatically update stock quantities")
    print("Calculate the total value of the available inventory")
    print("_______________________________________________________________")
print(display_menu())

#creating a dictionary
inventory = {
    "product": [input("Enter product name: ")],
    "quantity": [input("Enter product quantity: ")],
    "price":[input("Enter product price: ")]
 }

#adding a new product to the inventory
inventory["product"]=[input("Enter new product's name: ")]
inventory["quantity"]=[input("Enter new product's  quantity: ")]
inventory["price"]=[input("Enter new product's price: ")]

#view products in the inventory
def view_products():
    for i in range(len(inventory["product"])):
        print(f"Product: {inventory['product'][i]}, Quantity: {inventory['quantity'][i]}, Price: {inventory['price'][i]}")
view_products()

#updating product details
inventory["product"].append(input("Enter product name to update: "))
inventory["quantity"].append(input("Enter new product quantity: "))     
inventory["price"].append(input("Enter new product price: "))       

#delete a product
del inventory[input("Enter product name to delete: ")]
del inventory[input("Enter product quantity to delete: ")]
del inventory[input("Enter product price to delete: ")]

#Add a stock
inventory["stock"] = [input("Enter name of product stock: ")]
inventory["quantity"]=[input("Enter new product,s  quantity: ")]
inventory["price"]=[input("Enter newproduct's price: ")]

# record sold products and automatically updatig stock
inventory["sell_product"] = print(input("Enter the product sold: "))
del inventory["sell_product"]

#calculate total inventory value
total = sum(price for  _, price in inventory)
print("The total cost of inventory is")
print(f"Total: kshs.{total}")

print(inventory)