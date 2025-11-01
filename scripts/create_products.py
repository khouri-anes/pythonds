from utils.helpers import *
from utils.product import Product



def total_price():
    with open("../data/raw/data.txt",'r') as f:

        products = parse_product(clean_lines(f))
        return [Product(product[0], product[1], product[2]).total_value() for product in products]

print(total_price())