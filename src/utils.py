import psycopg2

from api_planes import SearchAreaData
from config import config_for_db, COUNTRIES


def create_db(db_name: str):
    """Функция создания базы данных"""
    connect = psycopg2.connect(dbname='postgres', **config_for_db())
    connect.autocommit = True
    cursor = connect.cursor()

    cursor.execute(f'DROP DATABASE IF EXISTS {db_name}')
    cursor.execute(f'CREATE DATABASE {db_name}')
    cursor.close()
    connect.close()

def create_tables(db_name: str):
    """Функция создания таблиц в базе данных"""
    connect = psycopg2.connect(dbname=db_name, **config_for_db())
    with connect:
        with connect.cursor() as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS country (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(255) NOT NULL UNIQUE
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS planes (
                    id SERIAL PRIMARY KEY,
                    icao24 VARCHAR(10) NOT NULL UNIQUE,
                    callsign VARCHAR(100),
                    country_reg VARCHAR(100) NOT NULL,
                    velocity DOUBLE PRECISION,
                    geo_altitude DOUBLE PRECISION,
                    locate_country_id INTEGER NOT NULL REFERENCES country(id)
                )
            """)

    connect.close()


def adding_data(db_name: str):
    connect = psycopg2.connect(dbname=db_name, **config_for_db())
    with connect:
        with connect.cursor() as cursor:
            for country in COUNTRIES:
                cursor.execute("""
                    INSERT INTO country (name)
                    VALUES (%s)
                    ON CONFLICT (name) DO NOTHING
                    RETURNING id
                """, (country, ))

                row = cursor.fetchone()
                if row:
                    country_id = row[0]
                else:
                    # Страна уже была, берём ID
                    cursor.execute("SELECT id FROM country WHERE name = %s", (country,))
                    row = cursor.fetchone()
                    country_id = row[0]
                searcher = SearchAreaData()
                airplanes = searcher.get_data(country)

                insert_plane = """
                                    INSERT INTO planes (
                                        icao24, callsign, country_reg, velocity, geo_altitude, locate_country_id
                                    )
                                    VALUES (%s, %s, %s, %s, %s, %s)
                                    ON CONFLICT (icao24) DO UPDATE SET
                                        callsign = EXCLUDED.callsign,
                                        country_reg = EXCLUDED.country_reg,
                                        velocity = EXCLUDED.velocity,
                                        geo_altitude = EXCLUDED.geo_altitude,
                                        locate_country_id = EXCLUDED.locate_country_id
                                """

                for plane in airplanes:
                    cursor.execute(
                        insert_plane,
                        (
                            plane['icao24'],
                            plane['callsign'],
                            plane['country_reg'],
                            plane['velocity'],
                            plane['geo_altitude'],
                            country_id,
                        )
                    )
    connect.close()

db_name = 'aeroplanes'
# create_db(db_name)
# create_tables(db_name)
adding_data(db_name)
