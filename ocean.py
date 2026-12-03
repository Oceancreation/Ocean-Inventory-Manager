import customtkinter as ctk
import sqlite3
from tkinter import ttk, messagebox
import os
import sys
import pandas as pd




def get_path(filename):
    if getattr(sys, 'frozen', False):
        application_path = os.path.dirname(sys.executable)
    else:
        application_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(application_path, filename)

FILE_NAME= get_path("products.xlsx")
products = []
LOW_STOCK_THRESHOLD = 10


def load_inventory():
    global products
    if os.path.exists(FILE_NAME):
        df = pd.read_excel(get_path(FILE_NAME))
        products = df.to_dict('records')
    else:
        products = []

def save_inventory():
    df = pd.DataFrame(products)
    df.to_excel(get_path(FILE_NAME), index=False)
    print(f"SAVED TO: {FILE_NAME}")


def hide_all_frames(): 
    add_frame.pack_forget()
    view_frame.pack_forget()
    search_frame.pack_forget()
    update_frame.pack_forget()
    delete_frame.pack_forget()
    lowstock_frame.pack_forget()


def update_dropdowns():
    if products:
       names = [p['Product Name'] for p in products]
       delete_dropdown.configure(values=names)
       update_dropdown.configure(values=names)
       delete_dropdown.set("Select a product")
       update_dropdown.set("Select a product")
    else:
        delete_dropdown.configure(values="No product")
        update_dropdown.configure(values="No product")
        delete_dropdown.set("No products")
        update_dropdown.set("No products")
def show_add():
    hide_all_frames()
    add_frame.pack(pady=20)

def show_view(): 
    hide_all_frames() 
    view_products() 
    view_frame.pack(pady=20)

def show_search(): 
   hide_all_frames()
   search_frame.pack(pady=20)

def show_update(): 
    hide_all_frames() 
    update_dropdowns() 
    update_frame.pack(pady=20)

def show_delete(): 
    hide_all_frames()
    update_dropdowns() 
    delete_frame.pack(pady=20)

def show_lowstock(): 
    hide_all_frames()
    check_low_stock()
    lowstock_frame.pack(pady=20)
    

def add_product():
    
    name = name_entry.get().strip()
    price = price_entry.get().strip()
    quantity = quantity_entry.get().strip()
    category = category_entry.get().strip()

    if not name or not price or not quantity or not category:
        messagebox.showerror("Error", "Please fill all fields")
        return
    try:
        products.append({
            "Product Name": name,
            "price": float(price),
            "quantity": int(quantity),
            "category": category.upper()
        })
        save_inventory()
        update_dropdowns()
        messagebox.showinfo("Success", f"Product {name} added successfully!")
        clear_entries()
    except ValueError:
        messagebox.showerror("Error", "Price and Quantity must be numbers")

def clear_entries(): 
    name_entry.delete(0, ctk.END)
    price_entry.delete(0, ctk.END)
    quantity_entry.delete(0, ctk.END)
    category_entry.delete(0, ctk.END)

def view_products():
    hide_all_frames()
    view_frame.pack(padx=5, pady=5, fill="x")
    view_textbox.delete("1.0", "end")
    load_inventory()
    if len(products) == 0:
        view_textbox.insert("end", "No products yet ")
        return
    for i, p in enumerate(products, 1):
        name = p.get('Product Name', 'N/A')
        price = p.get('price','N/A')
        quantity = p.get('quantity', 'N/A')
        category = p.get('category', 'N/A')


        
        text = f"{i}. {name} |  Price: ${price}  |  Quantity: {quantity}  |  Category: {category}\n" 
        view_textbox.insert("end", text)
        view_textbox.insert("end", "-"*100 + "\n\n")


def load_products_to_combobox():
    load_inventory()
    product_names = [p.get('Product Name') for p in products]
    update_dropdown.configure(values=product_names)
    if product_names:
        update_dropdown.set("Select a product")


def load_products_to_delete_combobox():
    load_inventory()
    product_names = [p.get('Product Name') for p in products]
    delete_dropdown.configure(values=product_names)
    if product_names:
        delete_dropdown.set("Select a products")
    else:
        delete_dropdown.set("No products")


def show_delete():
    hide_all_frames()
    delete_frame.pack(padx=5, pady=5, fill="x")
    load_products_to_delete_combobox()


def delete_product():

    name = delete_dropdown.get()
    if name=="" or name == "Select a product" or name == "No products":
        messagebox.showerror("Error", "Please enter Product Name to delete ")
        return
    load_inventory()
    global products
    found = any(str(p.get('Product Name', '')).lower() == name.lower() for p in products)
    
    if not found:
        messagebox.showerror("Error", f"Product {'name'} not found")
    products = [p for p in products if str(p.get('Product Name','')).lower()!= name.lower()]
    save_inventory()
    messagebox.showinfo("Success", f"{name} deleted")
    load_products_to_combobox()
    load_products_to_delete_combobox()
    
        



def show_update():
    hide_all_frames()
    update_frame.pack(padx=5, pady=5, fill="x")
    load_products_to_combobox()


def update_product():
    selected = update_dropdown.get()
    if selected == "Select a product" or selected =="":
        messagebox.showerror("Error", "Please select a product")
        return
    new_price = update_price_entry.get().strip()
    new_quantity = update_quantity_entry.get().strip()
    if new_price == "" or new_quantity == "":
        messagebox.showwarning("Warning", "Please fill both price and quantity")
    try:
       new_price = float(new_price)
       new_quantity = int(new_quantity)
    except ValueError:
        messagebox.showerror("Error", "price and quantity must be numbers")
    load_inventory()
    for p in products:
            
            if p.get('Product Name') == selected:
                p['price'] = new_price
                p['quantity'] = new_quantity
                save_inventory()

                messagebox.showinfo("Success", f"{selected} updated successfully ")
                load_products_to_combobox()
                update_price_entry.delete(0, "end")
                update_quantity_entry.delete(0, "end")
                return



def search_product():
    hide_all_frames()
    search_frame.pack(padx=5, pady=5, fill="x")
    search_results_textbox.delete("1.0", "end")
    load_inventory()
    name = search_entry.get().strip().lower()
    if name=="":
        messagebox.showerror("Warning", "Please enter a product name to search")
        return
    found_any =False
    for p in products:
        product_name = str(p.get('Product Name',)).lower()
        if name in product_name :
          found_any = True
          result = f"Name: {p.get('Product Name')}\n  |  Price: ${p.get('price')} |  Quantity: {p.get('quantity')} |  Category: {p.get('category')}\n"
          search_results_textbox.insert("end", result)
    if not found_any:
        search_results_textbox.insert("end", f"Product not found")
    search_entry.delete(0, "end")



def check_low_stock():
    hide_all_frames()
    lowstock_frame.pack(padx=5, pady=5, fill="x")
    low_stock_textbox.delete(1.0, "end")
    if not products:
        low_stock_textbox.insert(ctk.END, "No products in inventory")
        return
    found_low = False
    for p in products:
            quantity = int(p.get("quantity", 0))

            if quantity  <= LOW_STOCK_THRESHOLD:
              product_name = p.get('Product Name', p.get('product name', 'Unknown'))
              low_stock_textbox.insert(ctk.END, f"LOW STOCK :  {product_name}   |    Only {quantity} left!\n")
              found_low = True
    if not found_low:
        low_stock_textbox.insert(ctk.END, "All products are well stocked!")


window = ctk.CTk()
window.title("Ocean Inventory Manager")
window.geometry("1200x700")
window.resizable(True, True)


main_bg = ctk.CTkFrame(window, fg_color="navy")
main_bg.pack(fill="both", expand=True)

welcome_frame = ctk.CTkFrame(main_bg, fg_color="white", corner_radius=20)
welcome_frame.pack(pady=20, padx=30)
ctk.CTkLabel(welcome_frame, text="WELCOME TO", font=("Arial",16), text_color="gray").pack(pady=(10,5))
ctk.CTkLabel(welcome_frame, text="OCEAN INVENTORY", font=(
    "Arial", 32, "bold"), text_color="navy").pack(pady=(0, 10))

menu_frame = ctk.CTkFrame(window, fg_color= "transparent")
menu_frame.pack(pady=8, padx=15, fill="x")
buttons = [
    ("➕ADD PRODUCT", show_add, "royalblue"),
    ("📁VIEW PRODUCTS", show_view, "royalblue"),
    ("🔍SEARCH PRODUCT", show_search, "royalblue"),
    ("🔄UPDATE PRODUCT", show_update, "royalblue"),
    ("❌DELETE PRODUCT", show_delete, "royalblue"),
    (" LOW STO. ALERT", show_lowstock, "royalblue")
]
row = 0
column = 0
for i, (text, cmd, color) in enumerate(buttons):
    ctk.CTkButton(menu_frame, text=text, command=cmd, fg_color=color, hover_color="dodgerblue", text_color="white", width=140, height=40, corner_radius=15, font=("Arial", 14, "bold")).pack(side="left", padx=15, pady=15, expand=True)

add_frame = ctk.CTkFrame(window, fg_color="white", corner_radius=15)
add_frame.pack(padx=15, pady=8)

ctk.CTkLabel(add_frame, text="ADD NEW PRODUCT", font=("Arial", 20, "bold"),
              text_color="navy").grid(row=0, column=0, columnspan=4, pady=15, sticky="ew")
name_entry = ctk.CTkEntry(add_frame, width=300, height=40, font=("Arial", 12))
price_entry = ctk.CTkEntry(add_frame, width=300, height=40, font=("Arial", 12), placeholder_text="Price")
quantity_entry = ctk.CTkEntry(add_frame, width=300, height=40, font=("Arial", 12), placeholder_text="Quantity")
category_entry = ctk.CTkEntry(add_frame, width=300, height=40, font=(
    "Arial", 12), placeholder_text="Category")
labels = ["Product Name:", "Price($):", "Quantity:", "Category:"]
entries = [name_entry, price_entry, quantity_entry, category_entry]
for i, label in enumerate(labels):
    ctk.CTkLabel(add_frame, text=label, font=("Arial", 12, "bold"),
                 text_color="gray").grid(row=i+1, column=0, sticky="w", pady=10, padx=10)
    entries[i].grid(row=i+1, column=1, pady=10, padx=10)
ctk.CTkButton(add_frame, text="SAVE PRODUCT", command=add_product, fg_color="royalblue", hover_color="dodgerblue",
              text_color="white", width=200, height=50, corner_radius=15, font=("Arial", 14, "bold")).grid(row=5, column=0, columnspan=4, pady=20)


view_frame = ctk.CTkFrame(window, fg_color="white", corner_radius=15)
view_frame.pack(padx=15, pady=8 )
ctk.CTkLabel(view_frame, text="INVENTORY LIST", font=("Arial", 18, "bold")).pack(pady=10)
view_textbox = ctk.CTkTextbox(view_frame, width=700, height=180, font=("Arial", 12))
view_textbox.pack(pady=10, padx=10)


search_frame = ctk.CTkFrame(window, fg_color="white", corner_radius=15)
search_frame.pack(padx=40, pady=25)
ctk.CTkLabel(search_frame, text="SEARCH PRODUCT", font=("Arial", 18, "bold"), text_color="navy").pack(pady=10)
search_entry = ctk.CTkEntry(search_frame, width=400, height=40, font=("Arial", 12), placeholder_text="Enter product name")
search_entry.pack(pady=10)
ctk.CTkButton(search_frame, text="SEARCH", command=search_product, fg_color="royalblue", hover_color="dodgerblue", text_color="white", width=180, height=45, corner_radius=15,  font=("Arial", 14, "bold")).pack(pady=5)
search_results_textbox = ctk.CTkTextbox(search_frame, width=700, height=120, font=("Arial", 12))
search_results_textbox.pack(pady=10)
update_frame = ctk.CTkFrame(window, fg_color="white", corner_radius=15)
update_frame.pack(padx=15, pady=8)
ctk.CTkLabel(update_frame, text="UPDATE PRODUCT", font=("Arial", 18, "bold"), text_color="navy").grid(row=0, column=0, columnspan=4, pady=15)
ctk.CTkLabel(update_frame, text="Select Product:", font=("Arial", 12, "bold"), text_color="gray").grid(row=1, column=0, sticky="w", pady=10, padx=10)
update_var = ctk.StringVar()
update_dropdown = ctk.CTkComboBox(update_frame, width=280, height=40, font=("Arial", 12), state="readonly", dropdown_fg_color="white")
update_dropdown.set("Select Product")

update_dropdown.grid(row=1, column=1, pady=10, padx=10)
update_price_entry = ctk.CTkEntry(update_frame, width=280, height=40, font=("Arial", 12))
update_price_entry.grid(row=2, column=1, pady=10, padx=10)
ctk.CTkLabel(update_frame, text="New Price:", font=("Arial", 12, "bold"), text_color="gray",).grid(row=2, column=0, sticky="w", pady=10, padx=10)

ctk.CTkLabel(update_frame, text="New Quantity", font=("Arial", 12, "bold"), text_color="gray").grid(row=3, column=0, sticky="w", pady=10, padx=10)
update_quantity_entry = ctk.CTkEntry(update_frame, width=280, height=40, font=("Arial", 12))
update_quantity_entry.grid(row=3, column=1, padx=10, pady=10)
ctk.CTkButton(update_frame, text="UPDATE", command=update_product, fg_color="royalblue", hover_color="dodgerblue", text_color="white", width=200, height=50, corner_radius=15, font=("Arial", 14, "bold")).grid(row=4, column=0, columnspan=4, pady=20)



delete_frame = ctk.CTkFrame(window, fg_color="white", corner_radius=15)
delete_frame.pack(padx=15, pady=8)
ctk.CTkLabel(delete_frame, text="DELETE PRODUCT", font=("Arial", 18, "bold"), text_color="navy").pack(pady=15)
ctk.CTkLabel(delete_frame, text="Select Product:", font=("Arial", 12, "bold"), text_color="gray").pack(pady=5)
delete_var = ctk.StringVar()
delete_dropdown = ctk.CTkComboBox(delete_frame, width=300, height=40, font=("Arial",12), state="readonly", dropdown_fg_color="white")
delete_dropdown.set("Select Product")
delete_dropdown.pack(pady=10)
ctk.CTkButton(delete_frame, text="DELETE", command=delete_product, fg_color="royalblue", hover_color="dodgerblue", text_color="white", width=200, height=50,corner_radius=15, font=("Arial", 14, "bold")).pack(pady=15)


lowstock_frame = ctk.CTkFrame(window, fg_color="white", corner_radius=15)
lowstock_frame.pack(padx=15, pady=8)
ctk.CTkLabel(lowstock_frame, text="LOW STOCK ALERT", font=("Arial", 18, "bold"), text_color="navy").pack(pady=5)
low_stock_textbox = ctk.CTkTextbox(lowstock_frame, width=700, height=200, font=("Arial", 12))
low_stock_textbox.pack(pady=10)
ctk.CTkButton(lowstock_frame, text="CHECK LOW STOCK", command=check_low_stock, fg_color="royalblue", hover_color="dodgerblue", text_color="white", width=220, height=40, corner_radius=10,font=("Arial", 10, "bold")).pack(pady=10, padx=20)


load_inventory()
show_add()
window.mainloop()
