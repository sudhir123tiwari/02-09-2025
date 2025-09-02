
from product_manager import products, read_all 
from product_manager import create_product, read_by_id, update_product, delete_product
from product import Product

def menu():
    message='''
    1. Create product
    2. Read all products
    3. Read product by ID
    4. Update product
    5. Delete product
    6. Exit
    '''
    choice=int(input(message))
    if choice==1:
        name=input('Enter  Name of the product: ')
        description=input('Enter Description of the product: ')
        category=input('Enter Category of the product: ')
        tags=input('Enter Tags of the product: ')
        stock=int(input('Enter Stock of the product: '))
        price=float(input('Enter Price of the product: '))
        id=-1
        product=Product(id, name, description, category, tags, stock, price)
        print(create_product(product))
    elif choice==2:
        products=read_all()
        print("products")
        for product in products:
            print(product)
    elif choice==3:
        id=int(input('Enter id: '))
        product=read_by_id(id)
        if product is None:
            print('product not found')
        #new_product=int(input('Enter new product: '))
        else:
            print(product)
    elif choice==4:
        id=int(input('Enter index: '))
        product=read_by_id(id)
        if product is None:
            print('product not found')
        else:
            name=input('Enter  Name of the product: ')
            description=input('Enter Description of the product: ')
            category=input('Enter Category of the product: ')
            tags=input('Enter Tags of the product: ')
            stock=int(input('Enter Stock of the product: '))
            price=float(input('Enter Price of the product: '))
            new_product=Product(id, name, description, category, tags, stock, price)
            print(update_product(new_product))
    elif choice==5:
        id=int(input('Enter Id: '))
        product=read_by_id(id)
        if product is None:
            print('product not found')
        else:
            if input('Are you sure to delete (y/n): ')=='y':
                delete_product(id)
                print('product deleted successfully')
            else:
                print('product not deleted')
    elif choice==6:
        print('Exit')
    return choice
def menus():
    print('product management system')
    choice=menu()
    while choice!=6:
        choice=menu()
    print('exit from the system')
menus()
    
#create_product(4000)
#create_salary(3000)
#create_salary(8000)
#
## Read opration
#
#print(read_salaries())
#
#
# Update operation
#
#update_salary(1, 5000)
#print(salaries)
#
#
## Delete operation
#
#delete_salary(0)
#print(salaries)
#
#
#print(findread(3000))
#print(findread(1000))
