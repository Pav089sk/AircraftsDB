from abc import ABC, abstractmethod

import requests


class WorkWithApi(ABC):
    """Абстрактный класс для работы с API"""

    @abstractmethod
    def connector(self, *args, **kwargs):
        pass

    @abstractmethod
    def get_data(self, *args, **kwargs):
        pass


class SearchAreaData(WorkWithApi):
    """Класс получения координат страны и данных о самолетах"""

    def __init__(self):
        self.__url_coord = "https://nominatim.openstreetmap.org/search"
        self.__url_airplanes = "https://opensky-network.org/api/states/all"

    def connector(self, url: str, headers=None, params=None):
        """Метод подключения к API"""
        return requests.get(url, headers=headers, params=params)

    def get_data(self, country: str):
        """Метод получения данных о самолётах по координатам"""
        headers_nominatim = {
            "User-Agent": "test-app/1.0",
        }
        params_nominatim = {
            "country": country,
            "format": "json",
            "limit": 1,
        }
        try:
            response = self.connector(self.__url_coord, headers=headers_nominatim, params=params_nominatim)
            if response.status_code == 200:
                data = response.json()
                if not data:
                    return

                geo_coordinates = data[0].get("boundingbox")
                if geo_coordinates is None:
                    return
                # Параметры для фильтрации самолетов по их географическим координатам.
                params = {
                    "lamin": float(geo_coordinates[0]),
                    "lamax": float(geo_coordinates[1]),
                    "lomin": float(geo_coordinates[2]),
                    "lomax": float(geo_coordinates[3]),
                }
                response = self.connector(self.__url_airplanes, params=params)
                airplanes = response.json()["states"][:5] # УБРАТЬ СРЕЗ ПОЛЕ ЗАВЕРШЕНИЯ РАБОТЫ!!!!
                filtered_airplanes = []

                for airplane in airplanes:
                    filtered_airplanes.append({"icao24": airplane[0],
                                              "callsign": airplane[1].strip(),
                                              "country_reg": airplane[2],
                                              "velocity": airplane[9],
                                              "geo_altitude": airplane[13]})


                return self.__validation_airplanes(filtered_airplanes)


        except Exception as e:
            print(f"Ошибка при получении данных: {e}")
            return []

    @staticmethod
    def __validation_airplanes(airplanes):
        """Статический метод валидации и замены отсутствующих полей"""
        res = []
        for plane in airplanes:
            new_plane = plane.copy()
            icao24 = new_plane["icao24"]
            callsign = new_plane["callsign"]
            if icao24 is None:
                new_plane["icao24"] = callsign
            if new_plane["callsign"] is None:
                new_plane["callsign"] = new_plane["icao24"]
            res.append(new_plane)
        return res

countries = ['Canada', 'Greece', 'Japan', 'Egypt', 'Brazil']

if __name__ == "__main__":
    searcher = SearchAreaData()
    for country in countries:
        result = searcher.get_data(country)
        print(country)
        print(result)
        print('---------')