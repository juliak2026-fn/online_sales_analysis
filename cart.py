class Cart:
    def __init__(self):
        # Atributul care stochează lista produselor din coș
        self.cart_items = []

    def add_to_cart(self, product, quantity=1):
        """Adaugă un produs în coș cu cantitatea dorită."""
        # Stocăm produsul și cantitatea sub formă de dicționar în listă
        self.cart_items.append({"product": product, "quantity": quantity})
        return f"Adăugat în coș: {product.name} (x{quantity})"

    def calculate_total(self):
        """Calculează și returnează valoarea totală a coșului (suma de plată)."""
        total = sum(item["product"].price * item["quantity"] for item in self.cart_items)
        return total

    def display_cart(self):
        """Afișează conținutul coșului și suma totală de plată."""
        if not self.cart_items:
            return "\nCoșul de cumpărături este gol."
        else:
            # print("\n--- Conținutul Coșului de Cumpărături ---")
            # for item in self.cart_items:
            #     product = item["product"]
            #     qty = item["quantity"]
            #     subtotal = product.price * qty
                #return f"Produs: {product.name} | Preț unitar: {product.price} RON | Cantitate: {qty} | Subtotal: {subtotal} RON"            
            return f"Total de plată: {self.calculate_total():.2f} RON"
