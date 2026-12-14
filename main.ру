from city import city
from call import call
from subscriberList import subscriberList

# 1. Создаем города
msk = city(1, 'Москва', day_rate=5.0, night_rate=2.0)
spb = city(2, 'Санкт-Петербург', day_rate=4.5, night_rate=1.5)

# 2. Создаем абонентов
sub_list = subscriberList()
company_A = sub_list.newItem('8-800-111-22-33', '7701234567', 'ул. Ленина 1', 'Счет-001')
company_B = sub_list.newItem('8-800-444-55-66', '7809876543', 'Невский пр. 10', 'Счет-002')

# 3. Создаем переговоры (звонки)
call1 = call(1, '', company_A, msk, minutes=10, time_of_day='день', call_date='2023-10-01')
call2 = call(2, '', company_A, spb, minutes=15, time_of_day='ночь', call_date='2023-10-02')
call3 = call(3, '', company_B, msk, minutes=5, time_of_day='день', call_date='2023-10-03')

all_calls = [call1, call2, call3]

print('=== ВСЕ ЗАФИКСИРОВАННЫЕ ЗВОНКИ ===')
for c in all_calls:
    print(c.getInfoStr())

# ЗАПРОС 1: стоимость звонков абонента
print('\n=== ЗАПРОС 1: Общая стоимость для абонента ===')
target_sub = company_A.getName()
total = sum(c.getCost() for c in all_calls if c.getSubscriberName() == target_sub)
print(f'Абонент {target_sub} потратил: {total} руб.')

# ЗАПРОС 2: звонки в город
print('\n=== ЗАПРОС 2: Звонки в заданный город ===')
target_city = 'Москва'
for c in all_calls:
    if c.getCityName() == target_city:
        print(' -', c.getInfoStr())
