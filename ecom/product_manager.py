products=[]
#CRUD operations - Create, Read, Update, Delete
def create_product(product):
    global products
    if len(products)==0:
        product.id=1
    else:
        product.id=products[-1].id+1
    products.append(product)
    return products

def read_all():
    return products


# Read opration
def read_by_id(id):
    for product in products:
        if product.id==id:
            return product
    return None



# Update operation
def update_product(product):
    old_product=read_by_id(product.id)
    if old_product is None:
        return None
    old_product.name=product.name
    old_product.description=product.description
    old_product.category=product.category
    old_product.tags=product.tags
    old_product.stock=product.stock
    old_product.price=product.price
    #return products



# Delete operation
def delete_product(id):
    product=read_by_id(id)
    products.remove(product)
    #return products



#def findread(product):
#    for product in products:
#        if product.id==id:
#            return product
#    return None