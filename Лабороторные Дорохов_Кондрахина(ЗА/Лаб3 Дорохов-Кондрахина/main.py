from models import Hero


# 1. Создаём двух разных героев
hero1 = Hero("Warrior", 5, 100)
hero2 = Hero("Mage", 4, 60)


# 2. Выводим исходные данные
print("=== Исходные данные ===")
print(hero1.get_stats())
print(hero2.get_stats())


# 3. Наносим урон первому, лечим второго
print("\n=== После действий ===")
hero1.take_damage(30)
hero2.heal(20)
print(hero1.get_stats())
print(hero2.get_stats())


# 4. Тест на читерство
print("\n=== Тест на читерство ===")
hero1.__health = 9999   # Пытаемся взломать приватный атрибут
print(f"После попытки взлома: {hero1.get_stats()}")

