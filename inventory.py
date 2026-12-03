import json

FILE_NAME = "inventory.json"

from datetime import datetime

products = []

def load_inventory():

    global products

    try:
       
       with open("inventory.json", "r")as f:
         
         products = json.load(f)

         print("Product loaded successfully")

         print("-"*30)

         print(f"Total products loaded:{len(products)}")

         for i , s in enumerate(products,1):

            quantity = s.get('quantity',0)

            price = s.get('price',0)

            print(f"{i}. {s['product_name']}  |  Quantity: {s['quantity']}  |  Price: ${s['price']}")

    except FileNotFoundError:

        return []
    
        print("No previous Inventory Found . Starting new.")


def view_total_value():

    global products

    load_inventory()

    if len(products) == 0:

        print("Inventory is empty")

        return
    
    total = 0

    total += sum(p['price'] * p['quantity'] for p in products)
    print("-"*30)
    print(f"Total Amount Inventory value : ${total:.2f}")

def save_inventory():
    global products 
    with open("inventory.json", "w")as f:

        json.dump(products, f, indent=4)

    print("Product saved to inventory")

def add_product():

    global products

    
    print("="*20)

    print(" ---ADD PRODUCT--- ")

    print("="*20)

    product_name = input("Enter product name : ")

    price = float(input("Enter  price : $"))

    category = input("Enter product category : ")

    quantity = int(input("Enter product quantity : "))

    now = datetime.now()
    
    date = datetime.now().strftime("%Y_%m_%d")
    
    time = datetime.now().strftime("%I_%M_%p")
    
    new_product = {

            "product_name": product_name,
    
            "price": price,
    
            "category": category,

            "quantity": quantity,

            "date": date,
    
            "time": time

    
    }
    products.append(new_product)
    
    save_inventory()
    
    print(f"=== THIS PRODUCT HAS BEEN ADDED SUCCESSFULLY ===")


def view_all_products():

    print("="*20)

    print("---VIEW ALL PRODUCTS---")

    print("="*20)


    for i, s in enumerate(products, 1):
        
        date = s.get('date', 'No date')

        time = s.get('time', 'No time')

        datetime_str = f"{date}  |  {time}" if time else date
         
        print("_"*80)

        print(f"{i}. {datetime_str}  |  Product_ name : {s['product_name']}  |  Price: ${s['price']:.2f}")
              
        print(f"   Category: {s['category']}  |  Quantity: {s['quantity']}")

        price = s['price']

        quantity = s['quantity']

        total_amount = price * quantity 
        


def search_by_product_name():

    print("="*20)

    print(" ---SEARCH BY PRODUCT--- ")

    print("="*20)

    load_inventory()  

    product_name = input("Enter product name to search: ").strip().upper()

    found = False

    total_amount = 0

    for i, s in enumerate(products, 1):

        if s['product_name'].strip().upper() == product_name:

            
            
            date = s.get('date', 'No date')

            time = s.get('time', 'No time')

            datetime_str = f"{date}  |  {time}" if time !=  'No time' else date

            print("-"*80)

            print(f"{i}. {datetime_str}  |  Product_name: {s['product_name']}  |  Price: ${s['price']:.2f}")

            print(f"  Category: {s['category']}  |  Quantity: {s['quantity']}")

            price = s['price']

            quantity = s['quantity']

            total_amount = price * quantity 

            found = True


    if found:

        print("-"*80)

        print(f" TOTAL AMOUNT FOR {product_name}: $ {total_amount:.2f}")

    else:

        print(f"No record found for : {product_name}")





def delete_product():

    
    print("-"*30)

    print("---DELETE PRODUCT---")

    load_inventory()

    if len(products) == 0:

        print("No product to delete")

        return
    
    view_all_products()

    try:

        num = int(input("Enter product number to delete : "))

        if 1 <= num <= len(products):

            deleted = products.pop(num-1)

            confirmation = input("are you sure you want to delete this product? yes/no : ").strip().upper()

            if confirmation == "yes":
               
               print("This product have been deleted")

            


            save_inventory()

            print(f"Deleted:{deleted['product_name']}_${deleted['price']:.2f}")

        else:
            print("Invalid number!")

    except ValueError:

        print("Please enter a valid number")

def update_product():

    global products

    load_inventory()

    print("="*20)

    print("---UPDATE PRODUCT---")

    print("="*20)

    if len(products) == 0:

        print("Inventory is empty")

        return
    
    for i , s in enumerate(products , 1):
        
        print(f"{i}.  {s['product_name']}  |  Price: ${s['price']:.2f}  |  Category: {s['category']}  |  Quantity: {s['quantity']}")

    try:

        choice = int(input("Enter product number to update : "))

        if choice < 1 or choice > len(products):

            print ("Invalid product number ")

            return
    except ValueError:

        print("Please enter a valid number")

        return
    
    product = products [ choice - 1]

    print(f"\nYou selected : {product['product_name']}")

    print("\nWhat do you want to update?")

    print("1. Quantity")

    print("2. Price")

    print("3. Category")

    print("4. Product Name")

    print("5. All")

    option = input("Enter choice : ")

    if option == "1" or option == "5":

        product['quantity'] = int(input("Enter new quantity : "))

    if option == "2" or option == "5":

        product['price'] = float(input("Enter new price : "))

    if option == "3" or option == "5":

        product['category'] = input("Enter new category : ")

    if option == "4" or option == "5":

        product['product_name'] = input("Enter new product name : ").upper()


    now = datetime.now()

    product['date'] = now.strftime("%Y_%m_%d")

    product['time'] = now.strftime("%I_%M_%p")

    save_inventory()

    print(f"==={product['product_name']} UPDATED SUCCESSFULLY")

def low_stock():

    global products

    load_inventory()

    print("="*20)

    print("---LOW STOCK ALERT---")

    print("="*20)

    low_items = []

    for s in products :

        if s['quantity'] <= 5:

            low_items.append(s)

    if len(low_items) == 0:

        print("All products are well stocked")

    else:

        print(f"Warning! {len(low_items )} product(s) have low stock :")

        print("-"*50)

        for i , s in enumerate(low_items,1):

            print(f"{i}. {s['product_name']}  |  Quantity: {s['quantity']}  |  Category: {s['category']}")

            print("-"*50)

        print("Please restock soon! ")


while True:

    print("\n" + "="*35)

    print("=== OCEAN INVENTORY MANAGEMENT ===")

    print("="*35)

    print("1. Add Product")

    print("2. View All Product")

    print("3. Calculate Total ")

    print("4. Load inventory ")

    print("5. Save inventory")

    print("6. Delete Product")

    print("7. Update product")

    print("8. Low stock alert")

    print("9. Search By product")

    print("10. Exit")


    choice = input("Please enter your choice : ")

    if choice == '1':

        add_product()

    elif choice == '2':

        view_all_products()

    elif choice == '3':

        view_total_value()

    elif choice == '4':

        load_inventory()

    elif choice == '5':

        save_inventory()

    elif choice == '6':

        delete_product()

    elif choice == '7':

        update_product()

    elif choice == '8':
        low_stock()

    elif choice == '9':

        search_by_product_name()

    elif choice == '10':

        print("Exiting...Goodbye!")

        break

    else:

        print("Invalid choice,pls enter 1_10")
