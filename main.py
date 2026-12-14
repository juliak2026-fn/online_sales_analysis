from product import Product
from product_manager import ProductManager

# 1. Crearea instanței ProductManager
manager = ProductManager()

# 2. Adăugarea câtorva produse arbitrare
manager.add_product(Product("Laptop", 3500, 5))
manager.add_product(Product("Telefon", 2200, 5))
manager.add_product(Product("Căști Wireless", 450, 10))
manager.add_product(Product("Monitor", 1100, 6))

# 3. Afișarea produselor și a valorii totale a inventarului
# manager.display_products()
# manager.total_inventory_value()
