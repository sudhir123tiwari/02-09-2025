# id, name, descriptiton, caregory, tags, stock, price
class Product:
    def __init__(self, id, name, description, category, tags, stock, price):
        self.id = id
        self.name = name
        self.description = description
        self.category = category
        self.tags = tags
        self.stock = stock
        self.price = price

    def __str__(self):
        return f"[id={self.id}, name={self.name},description={self.description},category={self.category},tags={self.tags},stock={self.stock},price={self.price},]"
    def __repr__(self):
        return self.__str__()

mobile_vivo=Product(1, "Vivo V27", "Good camera Quality.", "Mobile", ["vivo", "v27", "8gb ram", "256gb storage"], 10, 29999)
print(mobile_vivo)