from src.db_manager import DBManager

from src.utils import create_db, create_tables, adding_data

db_name = 'aeroplanes'
create_db(db_name)
create_tables(db_name)
adding_data(db_name)

db = DBManager(db_name)

def print_planes(planes: list[tuple]):
    """Функция вывода построчной информации"""
    if not planes:
        print("Нет данных о самолётах.")
        return
    for row in planes:
        id_, icao, callsign, country, speed, altitude, country_id = row
        speed_str = f"{speed}" if speed is not None else "—"
        alt_str = f"{altitude}" if altitude is not None else "—"
        print(f"ID: {id_} | ICAO24: {icao or '—'} | Позывной: {callsign or '—'}")
        print(f"Страна: {country or '—'} | Скорость: {speed_str} | Высота: {alt_str} | Страна ID: {country_id}")
        print('-------\n')


while True:
    print("1 - Получить страны и количество самолетов")
    print("2 - Получить список всех самолетов")
    print("3 - Вывести среднюю скорость самолетов")
    print("4 - Получить список самолетов у которых скорость выше средней")
    print("5 - Введите символы позывного, найдутся самолеты с позывными содержащими эти символы")
    print("6 - Выход из программы")

    answer = input()

    if answer == "1":
        print("Страны и количество самолётов:")
        for country, count in db.get_countries_and_aeroplanes_count():
            print(f"{country}: {count}")
    elif answer == "2":
        planes = db.get_all_aeroplanes()
        print("\nСписок всех самолётов:")
        print_planes(planes)
    elif answer == "3":
        avg = db.get_avg_speed()
        print(f"\nСредняя скорость: {avg:.2f}")
    elif answer == "4":
        fast = db.get_aeroplanes_with_higher_speed()
        print(f"\nСамолёты со скоростью выше средней: {len(fast)}")
        print_planes(fast)
    elif answer == "5":
        symbol = input("Введите искомые символы: ").upper()
        matched = db.get_aeroplanes_with_keyword(symbol)
        print(f"\nНайдено самолётов с '{symbol}' в позывном: {len(matched)}")
        if matched:
            print_planes(matched)
        else:
            print("Совпадений нет.")
    elif answer == "6":
        print('Выход из программы')
        break
    else:
        print("Введенная команда отсутствует")

