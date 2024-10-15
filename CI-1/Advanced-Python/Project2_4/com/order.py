class Order:
    def __init__(self, code, datecmd, total):
        self.__code = code
        self.__datecmd = datecmd
        self.__total = total
        self.__client = None

    def get_code(self):
        return self.__code
    def set_code(self,code):
        self.__code = code

    def get_datecmd(self):
        return self.__datecmd
    def set_datecmd(self,datecmd):
        self.__datecmd = datecmd

    def get_total(self):
        return self.__total
    def set_total(self,total):
        self.__total = total

    def get_client(self):
        return self.__client
    def set_client(self, client):
        if self.__client != None:
            self.__client.remove_order(self)
        self.__client = client
        self.__client.add_order(self)
    def internal_set_client(self, client):
        self.__client = client

    def toStringSansClient(self):
        return f"Code: {self.__code}, Date: {self.__datecmd}, Total: {self.__total}"
    def toString(self):
        return f"Code: {self.__code}, Date: {self.__datecmd}, Total: {self.__total}\nClient: {self.__client.toString()}"
