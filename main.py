
class Employee():
    def __init__(self, name, lastname1, lastname2, status, address):
        self.name = name
        self.lastname1 = lastname1
        self.lastname2 = lastname2
        self.status = status
        self.__address = address
    def register_sell():
        pass
    def register_parameters():
        pass
    def register_outcome():
        pass
class Admin():
    def __init__(self, name, lastname1, lastname2):
        self.name = name
        self.lastname1 = lastname1
        self.lastname2 = lastname2
    def fire_employee():
        pass
    def register_employee():
        pass
class Register():
    def __init__(self, name, lastname1, lastname2, user, address, password):
        self.name = name
        self.lastname1 = lastname1
        self.lastname2 = lastname2 
        self.user = user
        self.address = address
        self.__password = password
    def new_employee():
        pass
class Loggin(Register):
    def __init__(self, user, password):
        self.user = user
        self._password = password
    def loggin():
        pass
def starting():
    titulo("Purified Water")
    datos = {
        "PRECIO_MEDIO": 10,
        "PRECIO_COMPLETO": 18,
        "PRECIO_LITRO": 4,
        "i": 0,
        "acumt_l": 0,
        "acumt_p": 0,
        "total_descuento": 0,
        "repeticion": "yes"
    }
    print("\033c")
    return datos

