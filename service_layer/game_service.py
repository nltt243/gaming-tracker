# -*- coding: utf-8 -*-
from domain.game import Game

from data_layer.game_repository import (
    add_game,
    get_all_games,
    get_one_game,
    update_game,
    delete_game,
    search_games
)

from domain.exceptions import GameHasSessionsError

from data_layer.speelsessie_repository import (
    get_sessions_of_one_game
)


def validate_game(game):

    if not game.name.strip():
        raise ValueError("De naam mag niet leeg zijn.")

    if not game.genre.strip():
        raise ValueError("Het genre mag niet leeg zijn.")

    if not game.platform.strip():
        raise ValueError("Het platform mag niet leeg zijn.")

    if not isinstance(game.rating, int):
        raise ValueError("De beoordeling moet een geheel getal zijn.")

    if game.rating < 0 or game.rating > 10:
        raise ValueError("De beoordeling moet tussen 0 en 10 liggen.")
        
        

def add_game_service_layer(name, genre, platform, rating):

    game = Game(
        None,
        name.strip(),
        genre.strip(),
        platform.strip(),
        rating
    )

    validate_game(game)

    return add_game(game)



def get_all_games_service_layer():

    return get_all_games()


def get_game_by_id(game_id):

    game = get_one_game(game_id)

    if game is None:
        raise ValueError("Game niet gevonden.")

    return game



def update_game_service_layer(game_id, name, genre, platform, rating):

    game = get_game_by_id(game_id)

    game.name = name.strip()
    game.genre = genre.strip()
    game.platform = platform.strip()
    game.rating = rating

    validate_game(game)

    return update_game(game)



def delete_game_service_layer(game_id):

    get_game_by_id(game_id)
    
    sessions = get_sessions_of_one_game(game_id)
    
    if sessions:
        raise GameHasSessionsError(
            "Deze game heeft gekoppelde speelsessies. "
            "Verwijder eerst de speelsessies."
        )

    return delete_game(game_id)



def find_games(search_term):

    search_term = search_term.strip()

    if not search_term:
        raise ValueError("De zoekterm mag niet leeg zijn.")

    return search_games(search_term)