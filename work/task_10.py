class Pet:
    def __init__(self, name):
        self.name = name
        self._hunger = 0
        self._boredom = 0
        self._age = 0          # ➤ вік
        self.is_alive = True   # ➤ стан життя

    @property
    def age(self):
        return self._age

    # Стан нудьги та голоду
    @property
    def mood(self):
        unhappiness = self._hunger + self._boredom
        if unhappiness < 5:
            return "чудовий"
        elif 5 <= unhappiness <= 10:
            return "нормальний"
        else:
            return "нещасний"

    # Плин часу: збільшує голод, нудьгу, перевіряє смерть
    def _pass_time(self):
        self._hunger += 1
        self._boredom += 1

        # ➤ Перевірка смерті
        if self._hunger > 20 or self._boredom > 20:
            self.is_alive = False

    def talk(self):
        if not self.is_alive:
            print(f"{self.name} вже помер… 😢")
            return

        print(f"Я {self.name}, я зараз почуваюсь {self.mood}. Мені {self.age} років.")
        self._pass_time()

    def eat(self, food=4):
        if not self.is_alive:
            print(f"{self.name} вже помер і не може їсти…")
            return

        print(f"{self.name} їсть! 😋")
        self._hunger -= food
        if self._hunger < 0:
            self._hunger = 0

        self._pass_time()

    def play(self, fun=4):
        if not self.is_alive:
            print(f"{self.name} вже помер і не може грати…")
            return

        print(f"Ти граєш зі {self.name}! 🎉")
        self._boredom -= fun
        if self._boredom < 0:
            self._boredom = 0

        self._age += 1   # ➤ Під час гри звірятко старішає

        self._pass_time()

def main():
    name = input("Як назвеш свого звірятка? ")
    pet = Pet(name)

    choice = None

    while choice != "0":
        # Перевірка життя
        if not pet.is_alive:
            print(f"⚠ {pet.name} помер від голоду або нудьги...")
            print("Гра завершена.")
            break

        print("""
        0 – Вийти
        1 – Послухати звірятко
        2 – Погодувати
        3 – Погратися
        """)

        choice = input("Ваш вибір: ")

        if choice == "1":
            pet.talk()
        elif choice == "2":
            pet.eat()
        elif choice == "3":
            pet.play()
        elif choice == "0":
            print("До зустрічі!")
        else:
            print("Невірний вибір!")

main()
