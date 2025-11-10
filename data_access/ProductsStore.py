from config.GeneralData import data_products
from utils.Plugins import Plugins

class ProductsStore:
    @classmethod
    def add_product(self, article, model, price, interests):
        new_id = data_products[-1]['product_id'] + 1
        new_data = {
            'id_product':new_id,
            'article':article,
            'model':model,
            'price':float(price),
            'interests':list(interests)
        }
        data_products.append(new_data)

    @classmethod
    def read_all_products(cls):
        for product in data_products:
            print(product)

    @classmethod
    def update_product(cls,article,model,price,interests):
        for product in data_products:
            if article == product["article"]:
                product.update({'model':model})
                product.update({'price':float(price)})
                product.update({'interests':list(interests)})
                break

    @classmethod
    def delete_product(self,id):
        update_id = Plugins()
        for index, product in enumerate(data_products):
            if product['product_id'] == id:
                data_products.pop(index)
                update_id.restore_index(data_products,'product_id',id)
                break