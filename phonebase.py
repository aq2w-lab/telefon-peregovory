from subscriberList import subscriberList
from cityList import cityList
from callList import callList


class phonebase:
    def __init__(self):
        self.__subscriberList = subscriberList()
        self.__cityList = cityList()
        self.__callList = callList()

    def clear(self):
        self.__callList.clear()
        self.__subscriberList.clear()
        self.__cityList.clear()

    def createSubscriber(self, code, name, inn='', address='', bank_account=''):
        return self.__subscriberList.createItem(code, name, inn, address, bank_account)

    def getSubscriber(self, code):
        return self.__subscriberList.findByCode(code)

    def getSubscriberList(self):
        return self.__subscriberList.getItems()

    def getSubscriberCodes(self):
        return self.__subscriberList.getCodes()

    def createCity(self, code, name, day_rate=0.0, night_rate=0.0):
        return self.__cityList.createItem(code, name, day_rate, night_rate)

    def getCity(self, code):
        return self.__cityList.findByCode(code)

    def getCityList(self):
        return self.__cityList.getItems()

    def getCityCodes(self):
        return self.__cityList.getCodes()

    def createCall(self, code, name='', sub=None, city_obj=None, minutes=0, time_of_day='день', call_date=''):
        return self.__callList.createItem(code, name, sub, city_obj, minutes, time_of_day, call_date)

    def getCall(self, code):
        return self.__callList.findByCode(code)

    def getCallList(self):
        return self.__callList.getItems()

    def getCallCodes(self):
        return self.__callList.getCodes()
