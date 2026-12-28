print("bestand wordt uitgevoerd")


#import settings
from domain.speelsessie import Speelsessie

from data_layer.database import initialisate_database
from domain.game import Game


from data_layer.game_repository import (
    add_game,
    #select_all_games,
   # select_one_game,
   # update_game,
    delete_game)

from data_layer.speelsessie_repository import (
    add_session,
    select_all_sessions,
    select_sessions_of_one_game,
    delete_gamesession)

from datetime import date

def main(): 
    print("Main wordt uitgevoerd")
    


    initialisate_database()

    game = Game(None, "GTA VI", "Action", "PS5", 9)
    game_id = add_game(game)

    print(f"Game ID: {game_id}")

    session = Speelsessie(
        None,
        game_id,
        date.today().isoformat(),
        180,
        "played history mode"
    )

    session_id = add_session(session)

    print(f"Session ID: {session_id}")

    print("\nAlle speelsessies bekijken:")

    for session in select_all_sessions():
        print(session)

    print("\nSpeelsessies van een bepaalde game:")

    for session in select_sessions_of_one_game(game_id):
        print(session)

    # delete_gamesession(session_id)


if __name__ == "__main__":
    main()
    