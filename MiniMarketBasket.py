# Practice dictionaries and loops.

# Products and prices:
# products = {"apple": 3, "banana": 5, "bread": 2, "milk": 4}

# Ask the user for 3 products.
# Calculate total price.
# Print:
# Your basket: apple, banana, milk
# Total price: 12 TL

products = {
    "apple": 3, 
    "banana": 5, 
    "bread": 2, 
    "milk": 4
    }

basket=[]
total_price=0

for i in range(3):
    product = input("enter a product:".lower())

    if(product in products):
        basket.append(product)
        total_price=total_price+products[product]
    else:
        print("item doesnt exist")

print("Your basket:",",".join(basket))
print("Total price:",total_price)

            
            