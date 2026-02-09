"""
Игровой цикл и меню
"""
import time
from civilization import Civilization
from ui import display_status, display_menu
from save_manager import save_game, load_game
from technologies import Era  # ДОБАВИТЬ ЭТОТ ИМПОРТ

class Game:
    def __init__(self):
        self.civ = None
        self.turn = 0
        
    def run(self):
        """Основной игровой цикл"""
        self.show_main_menu()
        
        while True:
            if self.civ:
                self.game_loop()
            else:
                break
    
    def show_main_menu(self):
        """Главное меню"""
        while True:
            print("\n" + "="*50)
            print("ГЛАВНОЕ МЕНЮ")
            print("="*50)
            print("1. Новая игра")
            print("2. Загрузить игру")
            print("3. Об игре")
            print("4. Выйти")
            
            choice = input("\nВыберите действие: ").strip()
            
            if choice == "1":
                self.start_new_game()
                break
            elif choice == "2":
                self.load_existing_game()
                break
            elif choice == "3":
                self.show_about()
            elif choice == "4":
                print("До свидания!")
                exit()
            else:
                print("❌ Неверный выбор")
    
    def start_new_game(self):
        """Начать новую игру"""
        print("\n" + "="*50)
        print("СОЗДАНИЕ НОВОЙ ЦИВИЛИЗАЦИИ")
        print("="*50)
        
        name = input("Название вашей цивилизации: ").strip() or "Рим"
        leader = input("Имя лидера: ").strip() or "Цезарь"
        
        print("\nВыберите стартовый бонус:")
        print("1. 🍎 +100 еды (Фермеры)")
        print("2. ⚒️ +50 производства (Строители)")
        print("3. 🔬 +30 науки (Мыслители)")
        
        bonus_choice = input("Ваш выбор (1-3): ").strip()
        
        self.civ = Civilization(name, leader)
        
        if bonus_choice == "1":
            self.civ.resources["🍎 Еда"] += 100
            print("✅ Вы получили +100 еды")
        elif bonus_choice == "2":
            self.civ.resources["⚒️ Производство"] += 50
            print("✅ Вы получили +50 производства")
        elif bonus_choice == "3":
            self.civ.resources["🔬 Наука"] += 30
            print("✅ Вы получили +30 науки")
        
        print(f"\n✨ Цивилизация '{name}' под руководством {leader} создана!")
        print("Начинаем в Каменном веке...")
        time.sleep(2)
    
    def load_existing_game(self):
        """Загрузить сохраненную игру"""
        print("\nДоступные сохранения:")
        import os
        saves = [f for f in os.listdir() if f.endswith('.civsave')]
        
        if not saves:
            print("❌ Нет сохраненных игр")
            return
        
        for i, save in enumerate(saves, 1):
            print(f"{i}. {save}")
        
        try:
            choice = int(input("\nВыберите номер сохранения: ")) - 1
            if 0 <= choice < len(saves):
                self.civ = load_game(saves[choice])
                print(f"✅ Игра '{saves[choice]}' загружена!")
                time.sleep(1)
            else:
                print("❌ Неверный номер")
        except (ValueError, IndexError):
            print("❌ Ошибка загрузки")
    
    def show_about(self):
        """Показать информацию об игре"""
        print("\n" + "="*50)
        print("ОБ ИГРЕ")
        print("="*50)
        print("Цивилизация: Симулятор развития")
        print("Версия: 1.0")
        print("\nЦель: развить свою цивилизацию от")
        print("Каменного века до Будущего!")
        print("\nУправляйте ресурсами, исследуйте")
        print("технологии, стройте города и переживите")
        print("случайные события.")
        print("\nНе дайте своей цивилизации погибнуть!")
        print("="*50)
        input("\nНажмите Enter для продолжения...")
    
    def game_loop(self):
        """Основной игровой цикл"""
        self.turn += 1
        
        # Показать статус
        display_status(self.civ, self.turn)
        
        # Проверка условий окончания
        if self.check_game_over():
            return
        
        # Показать меню действий
        action = display_menu()
        
        # Обработка действий
        if action == "1":
            self.research_technology()
        elif action == "2":
            self.build_building()
        elif action == "3":
            self.manage_city()
        elif action == "4":
            self.next_turn()
        elif action == "5":
            self.save_current_game()
        elif action == "6":
            self.show_main_menu()
        elif action == "7":
            print("До свидания!")
            exit()
    
    def research_technology(self):
        """Исследовать технологию"""
        from technologies import TECHNOLOGIES
        
        print("\n" + "="*50)
        print("ИССЛЕДОВАНИЕ ТЕХНОЛОГИЙ")
        print("="*50)
        
        available = []
        for tech_id, tech in TECHNOLOGIES.items():
            if tech_id not in self.civ.technologies:
                # Проверяем требования
                requirements_met = all(req in self.civ.technologies for req in tech.required_techs)
                if requirements_met:
                    available.append((tech_id, tech))
        
        if not available:
            print("❌ Нет доступных для исследования технологий")
            return
        
        for i, (tech_id, tech) in enumerate(available, 1):
            print(f"{i}. {tech.name} ({tech.cost} науки)")
            print(f"   {tech.description}")
            print(f"   Открывает: {', '.join(tech.unlocks) if tech.unlocks else 'ничего'}")
            print()
        
        try:
            choice = int(input("Выберите технологию: ")) - 1
            if 0 <= choice < len(available):
                tech_id, tech = available[choice]
                if self.civ.research_technology(tech_id):
                    print(f"✅ Технология '{tech.name}' исследована!")
            else:
                print("❌ Неверный выбор")
        except ValueError:
            print("❌ Ошибка ввода")
    
    def build_building(self):
        """Построить здание"""
        from buildings import BUILDINGS
        
        print("\n" + "="*50)
        print("СТРОИТЕЛЬСТВО ЗДАНИЙ")
        print("="*50)
        
        available = []
        for building_id, building in BUILDINGS.items():
            if building_id not in self.civ.buildings:
                # Проверяем требования
                tech_requirements_met = all(
                    req in self.civ.technologies 
                    for req in building.required_techs
                )
                if tech_requirements_met:
                    available.append((building_id, building))
        
        if not available:
            print("❌ Нет доступных для строительства зданий")
            return
        
        for i, (building_id, building) in enumerate(available, 1):
            cost_str = ", ".join([f"{v} {k}" for k, v in building.cost.items()])
            print(f"{i}. {building.name} [{cost_str}]")
            print(f"   {building.description}")
            print(f"   Производство: {building.production}")
            print()
        
        try:
            choice = int(input("Выберите здание: ")) - 1
            if 0 <= choice < len(available):
                building_id, building = available[choice]
                if self.civ.build_building(building_id):
                    print(f"✅ Здание '{building.name}' построено!")
            else:
                print("❌ Неверный выбор")
        except ValueError:
            print("❌ Ошибка ввода")
    
    def manage_city(self):
        """Управление городом"""
        print("\n" + "="*50)
        print("УПРАВЛЕНИЕ ГОРОДОМ")
        print("="*50)
        
        if not self.civ.cities:
            print("❌ У вас нет городов")
            return
        
        print(f"Столица: {self.civ.cities[0]['name']}")
        print(f"Население: {self.civ.cities[0]['population']}")
        print(f"Здания: {', '.join(self.civ.cities[0]['buildings']) if self.civ.cities[0]['buildings'] else 'Нет'}")
        print(f"Производство: {self.civ.cities[0]['production']}/ход")
        
        print("\nДействия:")
        print("1. Переименовать город")
        print("2. Сфокусироваться на производстве (+10% произв.)")
        print("3. Сфокусироваться на науке (+10% науки)")
        print("4. Сфокусироваться на еде (+10% еды)")
        
        choice = input("\nВыберите действие: ").strip()
        
        if choice == "1":
            new_name = input("Новое название: ").strip()
            if new_name:
                self.civ.cities[0]['name'] = new_name
                print(f"✅ Город переименован в '{new_name}'")
        elif choice in ["2", "3", "4"]:
            focus_type = ["⚒️ Производство", "🔬 Наука", "🍎 Еда"][int(choice)-2]
            self.civ.cities[0]['focus'] = focus_type
            print(f"✅ Фокус города изменен на '{focus_type}'")
    
    def next_turn(self):
        """Следующий ход"""
        print("\n" + "="*50)
        print(f"ХОД {self.turn + 1}")
        print("="*50)
        
        self.civ.process_turn()
        time.sleep(1)
    
    def save_current_game(self):
        """Сохранить текущую игру"""
        if not self.civ:
            print("❌ Нет активной игры для сохранения")
            return
        
        filename = input("Имя файла сохранения (без расширения): ").strip()
        if not filename:
            filename = f"{self.civ.name}_{self.turn}"
        
        filename = f"{filename}.civsave"
        
        if save_game(self.civ, filename, self.turn):
            print(f"✅ Игра сохранена как '{filename}'")
        else:
            print("❌ Ошибка сохранения")
    
    def check_game_over(self):
        """Проверить условия окончания игры"""
        if self.civ.population <= 0:
            print("\n" + "="*50)
            print("💀 ИГРА ОКОНЧЕНА")
            print("="*50)
            print("Ваша цивилизация погибла!")
            print(f"Достигнута эпоха: {self.civ.era.title}")
            print(f"Прожито ходов: {self.turn}")
            print(f"Исследовано технологий: {len(self.civ.technologies)}")
            input("\nНажмите Enter для продолжения...")
            self.civ = None
            return True
        
        # ИСПРАВЛЕННАЯ СТРОКА - сравниваем с Era.FUTURE
        if self.civ.era == Era.FUTURE:
            print("\n" + "="*50)
            print("🏆 ПОБЕДА!")
            print("="*50)
            print("Вы достигли Будущего!")
            print(f"Ваша цивилизация '{self.civ.name}'")
            print(f"прожила {abs(self.civ.year)} лет")
            print(f"и насчитывает {self.civ.population} человек!")
            input("\nНажмите Enter для продолжения...")
            self.civ = None
            return True
        
        return False