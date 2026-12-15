from generalList import generalList
from city import city


class cityList(generalList):
    def appendItem(self, value):
        if isinstance(value, city):
            generalList.appendItem(self, value)

    def createItem(self, code, name, day_rate=0.0, night_rate=0.0):
        if code in self.getCodes():
            print('Город с кодом %s уже существует' % (code,))
        else:
            c = city(code, name, day_rate, night_rate)
            self.appendItem(c)
            return c

    def newItem(self, name, day_rate=0.0, night_rate=0.0):
        c = city(self.getNewCode(), name, day_rate, night_rate)
        self.appendItem(c)
        return c
