import json

def add_product():
    name = input("Enter product name:")
    price = int(input("Enter product price:"))
    quantity = int(input("Enter product quantity:"))

    file = open("products.json", "r")
    products = json.load(file)
    file.close()

    product = {
        "name": name,
        "price": price,
        "quantity": quantity
    }

    products.append(product)

    file = open("products.json", "w")
    json.dump(products, file, indent=4)
    file.close()

    print("Product added successfully!")

add_product()         