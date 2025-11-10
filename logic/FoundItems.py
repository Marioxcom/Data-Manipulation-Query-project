from config.GeneralData import data_users


class FoundItems:
    @classmethod
    def found_product_by_name(cls,article):
        for product in data_users['productos']:
            if product["article"] == article:
                print(product.items())