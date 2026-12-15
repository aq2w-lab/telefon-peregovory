from general import general


class subscriber(general):
    def __init__(self, code=0, name='', inn='', address='', bank_account=''):
        general.__init__(self, code, name)  # name = номер телефона
        self.setInn(inn)
        self.setAddress(address)
        self.setBankAccount(bank_account)

    def setInn(self, value):
        self.__inn = value

    def setAddress(self, value):
        self.__address = value

    def setBankAccount(self, value):
        self.__bank_account = value

    def getInn(self):
        return self.__inn

    def getAddress(self):
        return self.__address

    def getBankAccount(self):
        return self.__bank_account

    def getInfoStr(self):
        return f"{self.getName()} (ИНН: {self.getInn()}, Адрес: {self.getAddress()})"
