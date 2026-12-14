from generalList import generalList
from subscriber import subscriber


class subscriberList(generalList):
    def appendItem(self, value):
        if isinstance(value, subscriber):
            generalList.appendItem(self, value)

    def createItem(self, code, name, inn='', address='', bank_account=''):
        if code in self.getCodes():
            print('Абонент с кодом %s уже существует' % (code,))
        else:
            s = subscriber(code, name, inn, address, bank_account)
            self.appendItem(s)
            return s

    def newItem(self, name, inn='', address='', bank_account=''):
        s = subscriber(self.getNewCode(), name, inn, address, bank_account)
        self.appendItem(s)
        return s
