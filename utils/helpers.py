from utils.product import Product


def clean_lines(lines):

    cleaned = [line.strip() for line in lines if line.strip()]
    return cleaned

def clean(lines):
    cleaned=[]
    for line in lines:
        line = line.strip()
        if line:
            cleaned.append(line)
    return cleaned

def parse_product(lines):
    products=[]
    for line in lines:
        parts = line.split(',')
        if len(parts) == 3:
            name,price,qt=parts
            try:
                pricef=float(price)
                qti=int(qt)
                products.append((name,pricef,qti))
            except:
                pass
    return products


if __name__ == "__main__":
    lines = ["Laptop,1000,3", " ", "Phone,500,5", "\n", "Tablet,700,2"]
    lines2 = ["Laptop,1000,3", "Phone,500,5", "Tablet,700,2"]
    # print(clean_lines(lines))
    # print(clean(lines))
    # print(parse_product(lines2))
    # p = Product("Laptop", 1000, 3)
    # print(p.total_value())
    # with open("../data/raw/data.txt")
