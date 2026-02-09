"""
Пользовательский интерфейс
"""
import os

def clear_screen():
    """Очистить экран"""
    os.system('cls' if os.name == 'nt' else 'clear')

def display_header(title: str):
    """Отобразить заголовок"""
    print("\n" + "="*60)
    print(f" {title}")
    print("="*60)

def display_status(civ, turn: int):
    """Отобразить статус цивилизации"""
    clear_screen()
    
    display_header(f"{civ.name} - Ход {turn}")
    
    print(f"👑 Лидер: {civ.leader}")
    print(f"🎭 Эпоха: {civ.era.title}")
    print(f"📅 Год: {abs(civ.year)} {'до н.э.' if civ.year < 0 else 'н.э.'}")
    print(f"👥 Население: {civ.population}")
    print(f"😊 Счастье: {civ.happiness}/100")
    
    print("\n📊 РЕСУРСЫ:")
    for resource, amount in civ.resources.items():
        print(f"  {resource}: {amount}")
    
    print(f"\n🔬 Исследовано технологий: {len(civ.technologies)}")
    print(f"🏗️  Построено зданий: {len(civ.buildings)}")
    
    if civ.history and len(civ.history) > 0:
        print("\n📜 ПОСЛЕДНИЕ СОБЫТИЯ:")
        for event in civ.history[-3:]:  # Последние 3 события
            print(f"  • {event}")

def display_menu() -> str:
    """Отобразить главное меню действий"""
    print("\n" + "="*60)
    print(" ДЕЙСТВИЯ")
    print("="*60)
    print("1. 🔬 Исследовать технологию")
    print("2. 🏗️  Построить здание")
    print("3. 🏙️  Управлять городом")
    print("4. ⏭️  Следующий ход")
    print("5. 💾 Сохранить игру")
    print("6. 🏠 Главное меню")
    print("7. 🚪 Выйти")
    print("="*60)
    
    while True:
        choice = input("\nВыберите действие (1-7): ").strip()
        if choice in ["1", "2", "3", "4", "5", "6", "7"]:
            return choice
        print("❌ Неверный выбор. Попробуйте снова.")

def display_technologies(technologies):
    """Отобразить список технологий"""
    if not technologies:
        print("❌ Нет доступных технологий")
        return
    
    for i, (tech_id, tech) in enumerate(technologies, 1):
        print(f"{i}. {tech.name} ({tech.cost} науки)")
        print(f"   {tech.description}")

def display_buildings(buildings):
    """Отобразить список зданий"""
    if not buildings:
        print("❌ Нет доступных зданий")
        return
    
    for i, (building_id, building) in enumerate(buildings, 1):
        cost_str = ", ".join([f"{v} {k}" for k, v in building.cost.items()])
        print(f"{i}. {building.name} [{cost_str}]")
        print(f"   {building.description}")

def display_game_over(win: bool, civ, turn: int):
    """Отобразить экран окончания игры"""
    clear_screen()
    
    if win:
        display_header("🏆 ПОБЕДА!")
        print(f"Поздравляем! Вы привели цивилизацию '{civ.name}'")
        print(f"в эпоху {civ.era.title}!")
    else:
        display_header("💀 ПОРАЖЕНИЕ")
        print(f"Цивилизация '{civ.name}' пала...")
    
    print(f"\n📊 ИТОГИ:")
    print(f"  Прожито ходов: {turn}")
    print(f"  Год: {abs(civ.year)} {'до н.э.' if civ.year < 0 else 'н.э.'}")
    print(f"  Население: {civ.population}")
    print(f"  Исследовано технологий: {len(civ.technologies)}")
    print(f"  Построено зданий: {len(civ.buildings)}")
    
    print(f"\n📜 ВАЖНЕЙШИЕ СОБЫТИЯ:")
    for event in civ.history[-5:]:  # Последние 5 событий
        print(f"  • {event}")
    
    input("\nНажмите Enter для продолжения...")