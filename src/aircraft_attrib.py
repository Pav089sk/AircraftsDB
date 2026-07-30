class Airplane:
    """Класс для работы с информацией о самолёте"""

    __slots__ = ("icao24", "callsign", "country", "velocity", "geo_altitude")

    def __init__(self, icao24, callsign, country, velocity):
        self.icao24 = str(icao24).strip()
        self.country = str(country).strip()
        # Валидация позывного
        if callsign is None or str(callsign).strip() == "":
            self.callsign = str(icao24)[0:3] + str(country)
        else:
            self.callsign = callsign

        # Валидация скорости
        if velocity is None:
            self.velocity = 0.0
        else:
            v = float(velocity)
            if v < 0:
                raise ValueError("Скорость не может быть отрицательной")
            self.velocity = v


    def __repr__(self):
        return f"{self.icao24} {self.callsign} ({self.country}) {self.velocity}"

    @classmethod
    def cast_to_object_list(cls, airplanes: dict) -> list:
        states = airplanes.get("states", [])
        planes = []
        for row in states:
            plane = cls.from_api_row(row)
            if plane:
                planes.append(plane)
        return planes

    def __le__(self, other):
        return self.velocity <= other.velocity

    def __ge__(self, other):
        return self.velocity >= other.velocity

    def __lt__(self, other):
        return self.velocity < other.velocity

    def __gt__(self, other):
        return self.velocity > other.velocity

    @classmethod
    def from_api_row(cls, row):
        if len(row) < 14:
            return None
        icao24 = str(row[0]).strip() if row[0] else None
        callsign = str(row[1]).strip() if row[1] else None
        country = str(row[2]).strip() if row[2] else None
        try:
            velocity = float(row[9]) if row[9] is not None else 0.0
        except (ValueError, TypeError):
            return None

        if velocity < 0:
            return None

        return cls(icao24=icao24, callsign=callsign, country=country, velocity=velocity)

    def to_dict(self):
        """Вспомогательный метод для сериализации (нужен для JSON)"""
        return {
            "icao24": self.icao24,
            "callsign": self.callsign,
            "country": self.country,
            "velocity": self.velocity
        }