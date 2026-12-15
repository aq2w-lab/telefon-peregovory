from generalList import generalList
from call import call


class callList(generalList):
    def appendItem(self, value):
        if isinstance(value, call):
            generalList.appendItem(self, value)

    def createItem(self, code, name='', sub=None, city_obj=None, minutes=0, time_of_day='день', call_date=''):
        if code in self.getCodes():
            print('Звонок с кодом %s уже существует' % (code,))
        else:
            c = call(code, name, sub, city_obj, minutes, time_of_day, call_date)
            self.appendItem(c)
            return c

    def newItem(self, sub, city_obj, minutes=0, time_of_day='день', call_date=''):
        c = call(self.getNewCode(), '', sub, city_obj, minutes, time_of_day, call_date)
        self.appendItem(c)
        return c
