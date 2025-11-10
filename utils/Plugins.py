class Plugins:
    @classmethod
    def restore_index(cls,data_dict,type_id,id):
        for valor in data_dict:
            if valor[type_id] > id:
                valor.update({type_id:valor[type_id] - 1})
    