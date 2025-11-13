import argparse
from abc import ABC, abstractmethod


# -----------------------------
# Класс заказа (Order)
# -----------------------------
class Order:
    def __init__(self, number: str):
        self.number = number

    def __repr__(self):
        return f"Order('{self.number}')"


# -----------------------------
# Абстрактный класс пользователя (User)
# -----------------------------
class User(ABC):
    def __init__(self, lastname, firstname, telephone, address):
        self.lastname = lastname
        self.firstname = firstname
        self.telephone = telephone
        self.address = address

    @abstractmethod
    def create(self):
        """Абстрактный метод для создания пользователя"""
        pass


# -----------------------------
# Класс сотрудника (Employee)
# -----------------------------
class Employee(User):
    def __init__(self, lastname, firstname, telephone, address, position, salary):
        super().__init__(lastname, firstname, telephone, address)
        self.position = position
        self.salary = salary

    def create(self):
        data = {
            'lastname': self.lastname,
            'firstname': self.firstname,
            'telephone': self.telephone,
            'address': self.address,
            'position': self.position,
            'salary': self.salary
        }
        with open("users.txt", "a", encoding="utf-8") as f:
            f.write(str(data) + "\n")
        print(f"✅ Сотрудник {self.firstname} {self.lastname} успешно добавлен.")


# -----------------------------
# Класс клиента (Client)
# -----------------------------
class Client(User):
    def __init__(self, lastname, firstname, telephone, address, order: Order):
        super().__init__(lastname, firstname, telephone, address)
        self.order = order

    def create(self):
        data = {
            'lastname': self.lastname,
            'firstname': self.firstname,
            'telephone': self.telephone,
            'address': self.address,
            'order': self.order.number
        }
        with open("users.txt", "a", encoding="utf-8") as f:
            f.write(str(data) + "\n")
        print(f"✅ Клиент {self.firstname} {self.lastname} успешно добавлен.")


# -----------------------------
# Класс парсера аргументов
# -----------------------------
class CArgparse:
    def __init__(self):
        self.parser = argparse.ArgumentParser(description="Модуль создания пользователей")
        self.parser.add_argument('-mode', choices=['auto', 'handle'], default='auto',
                                 help='Режим работы сценария: auto (по умолчанию) или handle')
        self.parser.add_argument('-lastname', type=str, help='Фамилия пользователя')
        self.parser.add_argument('-firstname', type=str, help='Имя пользователя')
        self.parser.add_argument('-telephone', type=str, help='Телефон пользователя')
        self.parser.add_argument('-address', type=str, help='Адрес пользователя')
        self.parser.add_argument('-position', type=str, help='Должность (для сотрудника)')
        self.parser.add_argument('-salary', type=float, help='Зарплата (для сотрудника)')
        self.parser.add_argument('-order', type=str, help='Номер заказа (для клиента)')
        self.parser.add_argument('-type', choices=['employee', 'client'], help='Тип создаваемого пользователя')

    def parse_args(self):
        return self.parser.parse_args()


# -----------------------------
# Класс сценариев
# -----------------------------
class CScenario:
    def __init__(self, args):
        self.args = args

    def run(self):
        if self.args.mode == 'auto':
            print("🚀 Запущен автоматический сценарий.")
            self.auto_scenario()
        elif self.args.mode == 'handle':
            print("🧭 Запущен ручной сценарий.")
            self.handle_scenario()

    def auto_scenario(self):
        """Автоматический сценарий: создаём примерных пользователей"""
        emp = Employee("Иванов", "Иван", "+79991112233", "Красноярск, Киренского, 26", "инженер", 120000)
        cli = Client("Петров", "Пётр", "+79994445566", "Красноярск, Свободный, 79", Order("Order-123"))
        emp.create()
        cli.create()

    def handle_scenario(self):
        """Ручной сценарий — данные вводятся через аргументы"""
        required = [self.args.lastname, self.args.firstname, self.args.telephone, self.args.address]
        if not all(required):
            print("❌ Ошибка: поля lastname, firstname, telephone и address обязательны!")
            return

        if self.args.type == 'employee':
            if not self.args.position or self.args.salary is None:
                print("❌ Для сотрудника необходимо указать position и salary!")
                return
            user = Employee(self.args.lastname, self.args.firstname, self.args.telephone,
                            self.args.address, self.args.position, self.args.salary)
        elif self.args.type == 'client':
            if not self.args.order:
                print("❌ Для клиента необходимо указать order!")
                return
            user = Client(self.args.lastname, self.args.firstname, self.args.telephone,
                          self.args.address, Order(self.args.order))
        else:
            print("❌ Укажите тип пользователя: -type employee или -type client")
            return

        user.create()


# -----------------------------
# Точка входа
# -----------------------------
if __name__ == "__main__":
    parser = CArgparse()
    args = parser.parse_args()
    scenario = CScenario(args)
    scenario.run()
