class Hero:
    """Класс героя игры"""

    def __init__(self, name, level, health):
        self.name = name
        self.level = level
        self.__health = health  # приватный атрибут здоровья

    def get_stats(self):
        """Возвращает строку с характеристиками героя"""
        return f"Герой: {self.name}, Уровень: {self.level}, Здоровье: {self.__health}"

    def take_damage(self, damage):
        """Получить урон (здоровье не ниже 0)"""
        self.__health -= damage
        if self.__health < 0:
            self.__health = 0
        # Признак мутации: мы меняем состояние объекта

    def heal(self, amount):
        """Лечение (увеличивает здоровье)"""
        self.__health += amount
        # Признак мутации: мы меняем состояние объекта