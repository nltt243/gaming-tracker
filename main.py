print("bestand wordt uitgevoerd")


from data_layer.database import initialize_database

from service_layer.statistieken import (
    get_total_playtime,
    get_total_hours,
    get_game_count,
    get_session_count,
    get_average_session_duration,
    get_most_played_game,
    get_games_sorted_by_playtime
)





def main(): 
    print("Main wordt uitgevoerd")
    


    initialize_database()
    
    
    print("=== GAMING STATISTICS ===")

    print(f"Aantal games: {get_game_count()}")

    print(f"Aantal sessies: {get_session_count()}")

    print(f"Totale speeltijd: {get_total_playtime()} minuten")

    print(f"Totale speeltijd: {get_total_hours():.2f} uur")

    print(
        f"Gemiddelde sessie: "
        f"{get_average_session_duration():.2f} minuten"
    )

    most_played = get_most_played_game()

    if most_played is not None:
        print(f"Meest gespeelde game: {most_played['name']}")
    else:
        print("Nog geen games gespeeld.")

    print("\nRanking:")

    for game in get_games_sorted_by_playtime():

        print(f"{game['name']}: {game['hours']} uur")




   


if __name__ == "__main__":
    main()
    