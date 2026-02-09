#!/usr/bin/env python3
"""
Главный файл запуска игры
"""
from game import Game

def main():
    """Запуск игры"""
    print("=" * 60)
    print("🚀 ЦИВИЛИЗАЦИЯ: СИМУЛЯТОР РАЗВИТИЯ")
    print("=" * 60)
    
    game = Game()
    game.run()

if __name__ == "__main__":
    main()