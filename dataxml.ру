import xml.dom.minidom
from data import data

class dataxml(data):
    def read(self):
        dom = xml.dom.minidom.parse(self.getInp())
        dom.normalize()
        for node in dom.childNodes[0].childNodes:
            if node.nodeType == node.ELEMENT_NODE and node.nodeName == 'city':
                code, name, day_rate, night_rate = 0, "", 0.0, 0.0
                for t in node.attributes.items():
                    if t[0] == "code": code = int(t[1])
                    if t[0] == "name": name = t[1]
                    if t[0] == "day_rate": day_rate = float(t[1])
                    if t[0] == "night_rate": night_rate = float(t[1])
                self.getLib().createCity(code, name, day_rate, night_rate)

            if node.nodeType == node.ELEMENT_NODE and node.nodeName == 'subscriber':
                code, name, inn, address, bank_account = 0, "", "", "", ""
                for t in node.attributes.items():
                    if t[0] == "code": code = int(t[1])
                    if t[0] == "name": name = t[1]
                    if t[0] == "inn": inn = t[1]
                    if t[0] == "address": address = t[1]
                    if t[0] == "bank_account": bank_account = t[1]
                self.getLib().createSubscriber(code, name, inn, address, bank_account)

            if node.nodeType == node.ELEMENT_NODE and node.nodeName == 'call':
                code, minutes, time_of_day, call_date = 0, 0, "день", ""
                sub_code, city_code = 0, 0
                for t in node.attributes.items():
                    if t[0] == "code": code = int(t[1])
                    if t[0] == "minutes": minutes = int(t[1])
                    if t[0] == "time_of_day": time_of_day = t[1]
                    if t[0] == "date": call_date = t[1]
                    if t[0] == "subscriber": sub_code = int(t[1])
                    if t[0] == "city": city_code = int(t[1])
                sub = self.getLib().getSubscriber(sub_code)
                city = self.getLib().getCity(city_code)
                self.getLib().createCall(code, '', sub, city, minutes, time_of_day, call_date)

    def write(self):
        dom = xml.dom.minidom.Document()
        root = dom.createElement("phonebase")
        dom.appendChild(root)

        for c in self.getLib().getCityList():
            ct = dom.createElement("city")
            ct.setAttribute('code', str(c.getCode()))
            ct.setAttribute('name', c.getName())
            ct.setAttribute('day_rate', str(c.getDayRate()))
            ct.setAttribute('night_rate', str(c.getNightRate()))
            root.appendChild(ct)

        for s in self.getLib().getSubscriberList():
            sb = dom.createElement("subscriber")
            sb.setAttribute('code', str(s.getCode()))
            sb.setAttribute('name', s.getName())
            sb.setAttribute('inn', s.getInn())
            sb.setAttribute('address', s.getAddress())
            sb.setAttribute('bank_account', s.getBankAccount())
            root.appendChild(sb)

        for cl in self.getLib().getCallList():
            cl_node = dom.createElement("call")
            cl_node.setAttribute('code', str(cl.getCode()))
            cl_node.setAttribute('subscriber', str(cl.getSubscriber().getCode()))
            cl_node.setAttribute('city', str(cl.getCity().getCode()))
            cl_node.setAttribute('minutes', str(cl.getMinutes()))
            cl_node.setAttribute('time_of_day', cl.getTimeOfDay())
            cl_node.setAttribute('date', cl.getDate())
            root.appendChild(cl_node)

        with open(self.getOut(), 'w', encoding='utf-8') as f:
            f.write(dom.toprettyxml(indent="  "))
