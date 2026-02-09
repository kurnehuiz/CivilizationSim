"""
Управление сохранениями игр
"""
import json
import os
from typing import Optional
from civilization import Civilization

def save_game(civ: Civilization, filename: str, turn: int) -> bool:
    """Сохранить игру в файл"""
    try:
        save_data = {
            "name": civ.name,
            "leader": civ.leader,
            "era": civ.era.name,
            "year": civ.year,
            "population": civ.population,
            "happiness": civ.happiness,
            "resources": civ.resources,
            "technologies": civ.technologies,
            "buildings": civ.buildings,
            "cities": civ.cities,
            "history": civ.history[-20:],  # Последние 20 записей
            "turn": turn,
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(save_data, f, ensure_ascii=False, indent=2)
        
        return True
    except Exception as e:
        print(f"❌ Ошибка сохранения: {e}")
        return False

def load_game(filename: str) -> Optional[Civilization]:
    """Загрузить игру из файла"""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            save_data = json.load(f)
        
        # Создаем цивилизацию
        civ = Civilization(save_data["name"], save_data["leader"])
        
        # Восстанавливаем состояние
        civ.year = save_data["year"]
        civ.population = save_data["population"]
        civ.happiness = save_data["happiness"]
        civ.resources = save_data["resources"]
        civ.technologies = save_data["technologies"]
        civ.buildings = save_data["buildings"]
        civ.cities = save_data["cities"]
        civ.history = save_data["history"]
        
        # Восстанавливаем эпоху
        from technologies import Era
        for era in Era:
            if era.name == save_data["era"]:
                civ.era = era
                break
        
        return civ
    except Exception as e:
        print(f"❌ Ошибка загрузки: {e}")
        return None

def list_saves() -> list:
    """Получить список сохранений"""
    saves = []
    for file in os.listdir():
        if file.endswith('.civsave'):
            saves.append(file)
    return saves

def delete_save(filename: str) -> bool:
    """Удалить сохранение"""
    try:
        os.remove(filename)
        return True
    except:
        return False