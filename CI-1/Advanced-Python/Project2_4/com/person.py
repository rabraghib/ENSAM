class Person:
    def __init__(self, person_id, name, city):
        self.__id = person_id
        self.__name = name
        self.__city = city
        self.__orders = []

    def get_id(self):
        return self.__id
    def set_id(self,person_id):
        self.__id = person_id

    def get_name(self):
        return self.__name
    def set_name(self,name):
        self.__name = name

    def get_city(self):
        return self.__city
    def set_city(self,city):
        self.__city = city

    def getOrders(self):
        return self.__orders
    def add_order(self,order):
        if order not in self.__orders:
            self.__orders.append(order)
            if order.get_client() != self:
                order.internal_set_client(self)
    def remove_order(self,order):
        if order in self.__orders:
            self.__orders.remove(order)
            order.internal_set_client(None)

    def get_total_orders(self):
        return sum(order.get_total() for order in self.__orders)

    def toString(self):
        txt = f"ID: {self.__id}, Name: {self.__name}, City: {self.__city}"
        if len(self.__orders) > 0:
            txt += f"\nOrders: ({self.get_total_orders()} total)"
        for order in self.__orders:
            txt += f"\n\t{order.toStringSansClient()}"
        return txt
