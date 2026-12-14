from general import general
from subscriber import subscriber
from city import city


class call(general):
    def __init__(self, code=0, name='', sub=None, city_obj=None, minutes=0, time_of_day='день', call_date=''):
        general.__init__(self, code, name)
        self.setSubscriber(sub)
        self.setCity(city_obj)
        self.setMinutes(minutes)
        self.setTimeOfDay(time_of_day)
        self.setDate(call_date)

    def setSubscriber(self, value):
        self.__subscriber = value

    def setCity(self, value):
        self.__city = value

    def setMinutes(self, value):
        self.__minutes = value

    def setTimeOfDay(self, value):
        self.__time_of_day = value

    def setDate(self, value):
        self.__date = value

    def getSubscriber(self):
        return self.__subscriber

    def getCity(self):
        return self.__city

    def getMinutes(self):
        return self.__minutes

    def getTimeOfDay(self):
        return self.__time_of_day

    def getDate(self):
        return self.__date

    def getCost(self):
        if self.__city is None:
            return 0
        if self.__time_of_day == 'день':
            return self.__minutes * self.__city.getDayRate()
        else:
            return self.__minutes * self.__city.getNightRate()

    def getSubscriberName(self):
        return self.__subscriber.getName() if self.__subscriber else ''

    def getCityName(self):
        return self.__city.getName() if self.__city else ''

    def getInfoStr(self):
        return (f"Дата: {self.getDate()}, абонент: {self.getSubscriberName()}, "
                f"город: {self.getCityName()}, {self.getMinutes()} мин., "
                f"{self.getTimeOfDay()}, стоимость: {self.getCost()}")
