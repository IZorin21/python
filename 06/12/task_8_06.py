class Human:

    default_name = "No name"
    default_age = 0

    def __init__(self, name=default_name, age=default_age):

        self.name = name
        self.age = age

        self.__money = 0
        self.__house = None

    def info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"House: {self.__house}")
        print(f"Money: {self.__money}")

    @staticmethod
    def default_info():
        print(f"Default Name: {Human.default_name}")
        print(f"Default Age: {Human.default_age}")

    def __make_deal(self, house, price):
        self.__money -= price
        self.__house = house
        print(f"{self.name} купив будинок '{house}' за {price} грн.")

    def earn_money(self, amount):
        if amount > 0:
            self.__money += amount 
            print(f"{self.name} заробив {amount} грн. Баланс: {self.__money} грн.")

    def buy_house(self, house, discount=0):
        final_price = house.final_price(discount)
        if self.__money >= final_price:
            self.__make_deal(house, final_price)
        else:
            print(f"Недостатньо грошей для покупки '{house}'. Потрібно {final_price} грн., "
              f"а у вас {self.__money} грн.")
 

class House:

    def __init__(self, area, price):
        self._area = area
        self._price = price

    def final_price(self, discount = 0):
        if not 0 <= discount <= 1:
            raise ValueError("Знижка повинна бути від 0 до 1")
        return self._price * (1 - discount)
    
class SmallHouse(House):
    def __init__(self, price):
        super().__init__(area=40, price=price)

def main():
    Human.default_info()
    person = Human("Sasha", 27)
    person.info()
    small_house = SmallHouse(8500)
    person.buy_house(small_house, discount=0.05)
    person.earn_money(20000)
    person.buy_house(small_house, discount=0.05)
    person.info()

if __name__ == "__main__":
    main()