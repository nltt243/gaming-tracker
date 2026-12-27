# -*- coding: utf-8 -*-
"""
Created on Wed Dec 23 14:41:02 2026

@author: noahl
"""
"""
import settings
from domain.speelsessie import Speelsessie
"""
from data_layer.database import initialisate_database
from domain.game import Game

from data_layer.game_repository import (
    add_game,
    select_all_games,
    select_one_game,
    update_game,
    delete_game)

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
    
    #add a game
    game = Game(None, "GTA VI", "Action", "PS5", 9)
    
    game_id = add_game(game)
    
    print(f"Game toegevoegd met ID: {game_id}")

    
    #Alle games ophalen
    print("\nAlle games:")
    
    for game in select_all_games():
        print(game)
        
    
    #1 game ophalen
    founded_game = select_one_game(game_id)
    
    print("\nGevonden game:")
    print(founded_game)
    
    
    #Game aanpassen
    founded_game.rating = 10
    
    update_game(founded_game)
    
    
    # Game verwijderen
    delete_game(game_id)

    print("\nGame verwijderd!")

    
    
    
    
if __name__ == "__main__":
    main()
    