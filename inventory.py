#Display menu
def display_menu():
    print("Add a new product")
    print("View all available products")
    print("View all available products")
    print("Update product details")
    print("Delete a product")
    print("Record incoming stock")
    print("Record sold products and automatically update stock quantities")
    print("Calculate the total value of the available inventory")
print(display_menu())

inventory = {
    input("Enter  products: ")
    }
d = inventory
#Add a new product
d = {
    input("Enter a new product: ")
}
#Display all products
print (d)
#search a product
d[input("Enter name of product you looking for: ")]
print(d)
#update a product
d[input("Enter the old product: ")] = input("Enter the new product: ")
print(d)
#deleting a product
del d["Enter a product to be removed: "]
print(d)
#Add a stock
d[input("Enter the new stock : ")]
print(d)
#sell product
input["Enter the product sold:  "]
del d[input("Enter the product sold: ")]
print(d) 


