from src.db_manager import DBManager

from src.utils import create_db, create_tables, adding_data

db_name = 'aeroplanes'
# create_db(db_name)
# create_tables(db_name)
# adding_data(db_name)

db = DBManager(db_name)

while True:
    print("1 - Получить страны и количество самолетов")
    print("2 - Получить количество всех самолетов") # Сделано именно в виде количества, для читаемости вывода
    print("3 - Вывести среднюю скорость самолетов")
    print("4 - Получить количество самолетов у которых скорость выше средней") # Сделано именно в виде количества, для читаемости вывода
    print("5 - Введите символы позывного, найдутся самолеты с позывными содержащими эти символы")
    print("6 - Выход из программы")

    answer = input()

    if answer == "1":
        print("Страны и количество самолётов:")
        for country, count in db.get_countries_and_aeroplanes_count():
            print(f"{country}: {count}")
    elif answer == "2":
        planes = db.get_all_aeroplanes()
        print(f"В базе данных всего {len(planes)} самолетов")
    elif answer == "3":
        avg = db.get_avg_speed()
        print(f"\nСредняя скорость: {avg:.2f}")
    elif answer == "4":
        fast = db.get_aeroplanes_with_higher_speed()
        print(f"\nСамолётов быстрее среднего: {len(fast)}")
    elif answer == "5":
        symbol = input("Введите искомые символы ").upper()
        matched = db.get_aeroplanes_with_keyword(symbol)
        print(f"Самолётов с {symbol} в позывном: {len(matched)}")
        print(matched)
    elif answer == "6":
        print('Выход из программы')
        break
    else:
        print("Введенная команда отсутствует")






