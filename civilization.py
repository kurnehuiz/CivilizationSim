"""
Класс цивилизации и основная игровая логика
"""
import random
from technologies import TECHNOLOGIES, Era
from buildings import BUILDINGS
from events import get_random_event

class Civilization:
    def __init__(self, name: str = "Рим", leader: str = "Цезарь"):
        self.name = name
        self.leader = leader
        self.era = Era.STONE_AGE
        self.year = -4000  # до н.э.
        self.population = 100
        self.happiness = 75  # 0-100
        
        # Ресурсы
        self.resources = {
            "🍎 Еда": 200,
            "⚒️ Производство": 100,
            "🔬 Наука": 50,
            "💰 Золото": 30,
        }
        
        # Игровой прогресс
        self.technologies = []
        self.buildings = []
        
        # Города
        self.cities = [{
            'name': f'{name} (столица)',
            'population': 100,
            'buildings': [],
            'production': 10,
            'focus': None,
        }]
        
        # История
        self.history = []
        self.add_history_entry("Основание цивилизации")
    
    def add_history_entry(self, event: str):
        """Добавить запись в историю"""
        self.history.append(f"{abs(self.year)} {'до н.э.' if self.year < 0 else 'н.э.'}: {event}")
    
    def research_technology(self, tech_id: str) -> bool:
        """Исследовать технологию"""
        if tech_id in self.technologies:
            return False
        
        tech = TECHNOLOGIES.get(tech_id)
        if not tech:
            return False
        
        # Проверка требований
        for req in tech.required_techs:
            if req not in self.technologies:
                return False
        
        # Проверка стоимости
        if self.resources["🔬 Наука"] < tech.cost:
            return False
        
        # Исследование
        self.resources["🔬 Наука"] -= tech.cost
        self.technologies.append(tech_id)
        
        # Проверка смены эпохи
        if tech.era != self.era:
            self.era = tech.era
            self.add_history_entry(f"Началась эпоха {tech.era.title}")
        
        self.add_history_entry(f"Исследована технология: {tech.name}")
        return True
    
    def build_building(self, building_id: str) -> bool:
        """Построить здание"""
        if building_id in self.buildings:
            return False
        
        building = BUILDINGS.get(building_id)
        if not building:
            return False
        
        # Проверка требований
        for req in building.required_techs:
            if req not in self.technologies:
                return False
        
        # Проверка ресурсов
        for resource, cost in building.cost.items():
            if self.resources.get(resource, 0) < cost:
                return False
        
        # Строительство
        for resource, cost in building.cost.items():
            self.resources[resource] -= cost
        
        self.buildings.append(building_id)
        self.cities[0]['buildings'].append(building.name)
        
        self.add_history_entry(f"Построено здание: {building.name}")
        return True
    
    def process_turn(self):
        """Обработать один ход"""
        self.year += 50
        
        # Производство ресурсов
        self.produce_resources()
        
        # Потребление ресурсов
        self.consume_resources()
        
        # Рост населения
        self.grow_population()
        
        # Случайное событие
        if random.random() < 0.4:  # 40% шанс
            event = get_random_event()
            self.apply_event(event)
        
        # Авто-исследование при избытке науки
        if self.resources["🔬 Наука"] > 500:
            self.auto_research()
    
    def produce_resources(self):
        """Производство ресурсов за ход"""
        # Базовая добыча
        self.resources["🍎 Еда"] += self.population // 20
        self.resources["🔬 Наука"] += len(self.technologies) * 5
        
        # Производство от зданий
        for building_id in self.buildings:
            building = BUILDINGS[building_id]
            for resource, amount in building.production.items():
                self.resources[resource] += amount
    
    def consume_resources(self):
        """Потребление ресурсов"""
        # Потребление еды
        food_needed = self.population // 10
        food_available = self.resources["🍎 Еда"]
        
        if food_available >= food_needed:
            self.resources["🍎 Еда"] -= food_needed
            self.happiness = min(100, self.happiness + 2)
        else:
            # Голод
            starvation = (food_needed - food_available) // 5
            self.population = max(10, self.population - starvation)
            self.resources["🍎 Еда"] = 0
            self.happiness = max(0, self.happiness - 10)
            
            if starvation > 0:
                self.add_history_entry(f"Голод! Погибло {starvation} человек")
                print(f"⚠️  Голод! Погибло {starvation} человек")
    
    def grow_population(self):
        """Рост населения"""
        if self.happiness > 70 and self.resources["🍎 Еда"] > self.population:
            growth_rate = self.happiness / 100
            growth = max(1, int(self.population * growth_rate / 50))
            self.population += growth
            self.add_history_entry(f"Рост населения на {growth} человек")
            print(f"📈 Население выросло на {growth}")
    
    def apply_event(self, event):
        """Применить событие"""
        print(f"\n🎲 {event.name}")
        print(event.description)
        
        for effect in event.effects:
            resource, change = effect.split(':')
            change = int(change)
            
            if resource in self.resources:
                self.resources[resource] = max(0, self.resources[resource] + change)
                print(f"  {resource}: {'+' if change > 0 else ''}{change}")
            elif resource == "population":
                self.population = max(10, self.population + change)
                print(f"  👥 Население: {'+' if change > 0 else ''}{change}")
            elif resource == "happiness":
                self.happiness = max(0, min(100, self.happiness + change))
                print(f"  😊 Счастье: {'+' if change > 0 else ''}{change}")
        
        self.add_history_entry(f"Событие: {event.name}")
    
    def auto_research(self):
        """Автоматическое исследование технологий"""
        for tech_id, tech in TECHNOLOGIES.items():
            if tech_id not in self.technologies:
                # Проверяем требования
                requirements_met = all(req in self.technologies for req in tech.required_techs)
                if requirements_met and self.research_technology(tech_id):
                    print(f"🤖 Авто-исследование: {tech.name}")
                    break
    
    def get_available_technologies(self):
        """Получить список доступных технологий"""
        available = []
        for tech_id, tech in TECHNOLOGIES.items():
            if tech_id not in self.technologies:
                requirements_met = all(req in self.technologies for req in tech.required_techs)
                if requirements_met:
                    available.append((tech_id, tech))
        return available
    
    def get_available_buildings(self):
        """Получить список доступных зданий"""
        available = []
        for building_id, building in BUILDINGS.items():
            if building_id not in self.buildings:
                requirements_met = all(req in self.technologies for req in building.required_techs)
                if requirements_met:
                    available.append((building_id, building))
        return available