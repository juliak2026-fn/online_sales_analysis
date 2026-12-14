import random
from product import Product
from product_manager import ProductManager
from cart import Cart

# 1. Crearea instanței ProductManager și popularea inventarului
manager = ProductManager()

# 2. Adăugarea câtorva produse arbitrare
manager.add_product(Product("Laptop", 3500, 3))
manager.add_product(Product("Telefon", 2200, 5))
manager.add_product(Product("Căști Wireless", 450, 10))
manager.add_product(Product("Monitor", 1100, 4))
manager.add_product(Product("Tastatură Mecanică", 300, 8))

# 2. Crearea instanței clasei Cart
cart = Cart()

# 3. Selectarea aleatorie a 3 produse din lista ProductManager și adăugarea lor în coș
if len(manager.products) >= 3:
    selected_products = random.sample(manager.products, 3)
    for product in selected_products:
        cart.add_to_cart(product)
else:
    print("Nu sunt suficiente produse în inventar pentru a selecta 3 articole.")

# 4. Afișarea conținutului coșului și a valorii totale de plată
cart.display_cart()

# 5. Afișarea produselor și a valorii totale a inventarului
manager.display_products()
manager.total_inventory_value()
