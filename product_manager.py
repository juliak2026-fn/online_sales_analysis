from product import Product

class ProductManager:
    def __init__(self):
        # Atributul care stochează lista tuturor produselor disponibile
        self.products = []

    def add_product(self, product):
        """Adaugă un produs nou în listă."""
        self.products.append(product)
        return f"Produsul '{product.name}' a fost adăugat."

    def display_products(self):
        """Afișează toate produsele disponibile."""
        if not self.products:
            return "Nu există produse disponibile în stoc."
        else: 
            print("\n--- Lista Produselor Disponibile ---")
            for product in self.products:
                # Presupune că obiectul product are atributele name, price și quantity
                return f"Produs: {product.name} | Preț: {product.price} RON | Cantitate: {product.quantity}"

    def remove_product(self, product_name):
        """Elimină un produs din listă după nume."""
        for product in self.products:
            if product.name.lower() == product_name.lower():
                self.products.remove(product)
                print(f"Produsul '{product.name}' a fost eliminat.")
                return
        print(f"Produsul '{product_name}' nu a fost găsit în inventar.")

    def total_inventory_value(self):
        """Calculează și afișează valoarea totală a tuturor produselor."""
        total = sum(product.price * product.quantity for product in self.products)        
        return f"\nValoarea totală a inventarului: {total:.2f} RON"
