class Tomato:
    
    states = ["Відсутня", "Цвітіння", "Зелений", "Червоний"]

    def __init__(self, index):
        self._index = index
        self._state = Tomato.states[0] 

    def grow(self):
        """Перехід на наступну стадію дозрівання"""
        current_index = Tomato.states.index(self._state)
        if current_index < len(Tomato.states) - 1:
            self._state = Tomato.states[current_index + 1]
        print(f"Tomato {self._index} is {self._state.lower()}")

    def is_ripe(self):
        return self._state == Tomato.states[-1]

class TomatoBush:

    def __init__(self, num_tomatoes):
        self.tomatoes = [Tomato(i) for i in range(num_tomatoes)]

    def grow_all(self):
        for tomato in self.tomatoes:
            tomato.grow()

    def all_are_ripe(self):
        return all(tomato.is_ripe() for tomato in self.tomatoes)

    def give_away_all(self):
        self.tomatoes.clear()

class Gardener:

    def __init__(self, name, plant):
        self.name = name
        self._plant = plant  # приватний атрибут: рослина

    def work(self):
        print("Gardener is working...")
        self._plant.grow_all()
        print("Gardener finished")

    def harvest(self):
        print("Gardener is harvesting...")
        if self._plant.all_are_ripe():
            self._plant.give_away_all()
            print("Harvesting is finished")
        else:
            print("Too early! Your plant is green and not ripe.")

    @staticmethod
    def knowledge_base():
        print(
            "Harvest time for tomatoes should ideally occur\n"
            "when the fruit is a mature green and\n"
            "then allowed to ripen off the vine.\n"
            "This prevents splitting or bruising\n"
            "and allows for a measure of control over the ripening process."
        )

