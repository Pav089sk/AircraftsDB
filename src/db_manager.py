import psycopg2

from config import config_for_db


class DBManager:
    """Класс для работы с созданной базой данных"""

    def __init__(self, db_name: str):
        self.__db_name = db_name

    def connect_in_bd(self, query: str, params=None):
        """Метод открытия/закрытия соединения"""
        connect = psycopg2.connect(dbname=self.__db_name, **config_for_db())

        with connect:
            with connect.cursor() as cursor:
                cursor.execute(query, params)
                res = cursor.fetchall()
        connect.close()

        return res

    def get_countries_and_aeroplanes_count(self):
        """Получает список всех стран и количество самолетов в их воздушных пространствах"""
        query = """
                SELECT
                    c.name AS country_name,
                    COUNT(p.id) AS planes_count
                FROM country AS c
                LEFT JOIN planes AS p ON p.locate_country_id = c.id
                GROUP BY c.id, c.name
                ORDER BY c.name;
            """
        return self.connect_in_bd(query)

    def get_all_aeroplanes(self):
        """Получает список всех воздушных судов"""
        return self.connect_in_bd("SELECT * FROM planes")

    def get_avg_speed(self):
        """Получает среднюю скорость по самолетам."""
        result = self.connect_in_bd("""SELECT AVG(velocity) as avg_speed from planes""")
        return float(result[0][0])

    def get_aeroplanes_with_higher_speed(self):
        """Получает список всех самолетов, у которых скорость выше средней"""
        result = self.connect_in_bd(
            """SELECT * FROM planes WHERE velocity > (SELECT AVG(velocity)
            FROM planes)"""
        )
        return result

    def get_aeroplanes_with_keyword(self, keyword: str):
        """Получает список всех самолетов, в позывном которых содержатся переданные в метод символы"""
        query = "SELECT * FROM planes WHERE callsign LIKE %s"
        param = f"%{keyword}%"
        return self.connect_in_bd(query, (param,))
