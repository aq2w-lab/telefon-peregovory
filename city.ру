from general import general


class city(general):
    def __init__(self, code=0, name='', day_rate=0.0, night_rate=0.0):
        general.__init__(self, code, name)
        self.setDayRate(day_rate)
        self.setNightRate(night_rate)

    def setDayRate(self, value):
        self.__day_rate = value

    def setNightRate(self, value):
        self.__night_rate = value

    def getDayRate(self):
        return self.__day_rate

    def getNightRate(self):
        return self.__night_rate

    def getInfoStr(self):
        return f"{self.getName()} (День: {self.getDayRate()}, Ночь: {self.getNightRate()})"
