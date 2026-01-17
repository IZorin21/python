class KgToPounds:

    def __init__(self, kg):
        self.kg = kg

    @property
    def kg(self):
        return self.__kg

    @kg.setter
    def kg(self, new_kg):
        if isinstance(new_kg, (int, float)):
            self.__kg = new_kg
        else:
            print('Кілограми задаються лише числами')
    
    def to_pounds(self):
        return self.__kg * 2.205
