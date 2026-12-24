# -*- coding: utf-8 -*-
"""
Created on Wed Dec 23 14:41:02 2026

@author: noahl
"""
"""
import settings
from domain.game import Game
from domain.speelsessie import Speelsessie
"""
from data_layer.database import initialisate_database


def main():
    """
    game = Game(1, "GTA VI", "Action", "PS5", 9)
    
    session = Speelsessie(1, 1, "23-12-2026", 180)
    
    print(game)
    print(session)
    
    print(f"Speeltijd: {session.bereken_uren():.2f} uur")
    
    print("Gaming Tracker")
    print(settings.DATABASE_PATH)
    print(settings.REPORTS_PATH)
    """
    
    initialisate_database()
    
    print("Gaming Tracker")
    print("Database succesvol geïnitialiseerd!")

if __name__ == "__main__":
    main()
    