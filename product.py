class Product:
    def __init__(self, name="", price=0.0, quantity=0):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Denumirea produsului trebuie completata.")        
        self.name = name.strip()
        
        self.__price = price
        
        if not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("Cantitatea trebuie sa fie un numar intreg si mai mare decat 0.")
        self.quantity = quantity

    def __repr__(self):
        return f"Denumire: {self.name}, pret: {self.__price}, cantitate: {self.quantity}, descriere {self._description}"

    @property
    def price(self):
        return self.__price        

    @price.setter
    def price(self, value):
        if not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("Pretul trebuie sa fie un numar mai mare decat 0.")
        self.__price = float(value)
            
    @property
    def quantity(self):
        return self._quantity        

    @quantity.setter
    def quantity(self, value):
        if not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("Cantitatea trebuie sa fie un numar mai mare decat 0.")
        self._quantity = float(value)

    def display_info(self):  
        return f"Produsul: {self.name}, pretul: {self.__price}, cantitate: {self.quantity},"