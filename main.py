print("bestand wordt uitgevoerd")


from data_layer.database import initialize_database

from datetime import date

from service_layer.game_service import (
    add_game_service_layer,
    find_games,
    delete_game_service_layer)


from service_layer.speelsessie_service import (
    add_session_service_layer,
    get_sessions_by_game,
    delete_session_service_layer)


def main(): 
    print("Main wordt uitgevoerd")
    


    initialize_database()
    
    
    game_id = add_game_service_layer("GTA V", "Action", "PC", 9)

    session_id = add_session_service_layer(
        game_id,
        date.today().isoformat(),
        120,
        "Online gespeeld"
    )

    print("Zoekresultaten:")

    for game in find_games("GTA"):
        print(game)

    print("\nSpeelsessies:")

    for session in get_sessions_by_game(game_id):
        print(session)

    try:
        add_game_service_layer("Minecraft", "Sandbox", "PC", 15)

    except ValueError as error:
        print(f"\nFout: {error}")

    delete_session_service_layer(session_id)
    delete_game_service_layer(game_id)


   


if __name__ == "__main__":
    main()
    