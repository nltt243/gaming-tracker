from datetime import date, timedelta

from data_layer.database import initialize_database

from service_layer.game_service import (
    add_game_service_layer,
    get_all_games_service_layer
)

from service_layer.speelsessie_service import add_session_service_layer


def seed_database():

    initialize_database()

    if get_all_games_service_layer():
        print("De database bevat al games.")
        return

    games = [
        ("GTA VI", "Action", "PS5", 9),
        ("EA Sports FC 26", "Sport", "PS5", 8),
        ("Minecraft", "Sandbox", "PC", 9),
        ("Fortnite", "Battle Royale", "PC", 8),
        ("Call of Duty", "FPS", "PS5", 8),
        ("Red Dead Redemption 2", "Adventure", "PS5", 10),
        ("Rocket League", "Sport", "PS5", 7),
        ("Tekken 8", "Fighting", "PS5", 8)
    ]

    game_ids = []

    for game in games:

        game_id = add_game_service_layer(
            game[0],
            game[1],
            game[2],
            game[3]
        )

        game_ids.append(game_id)
        
        
        
        
        
    sessions = [
        (game_ids[0], 10, 120, "Online gespeeld"),
        (game_ids[0], 5, 180, "Missies uitgevoerd"),
        (game_ids[0], 1, 60, "Met vrienden gespeeld"),

        (game_ids[1], 8, 90, "Online wedstrijden"),
        (game_ids[1], 3, 60, "Career mode"),

        (game_ids[2], 7, 120, "Survival mode"),
        (game_ids[2], 2, 180, "Gebouwd met vrienden"),

        (game_ids[3], 6, 90, "Battle Royale"),
        (game_ids[3], 1, 60, "Ranked games"),

        (game_ids[4], 4, 120, "Multiplayer"),
        (game_ids[4], 2, 60, "Online gespeeld"),

        (game_ids[5], 9, 180, "Story mode"),
        (game_ids[5], 3, 120, "Wereld verkend"),

        (game_ids[6], 5, 45, "Competitive"),
        (game_ids[6], 1, 75, "Met vrienden"),

        (game_ids[7], 2, 60, "Training mode")
    ]

    for session in sessions:
        
        """
        De voorbeeldgegevens gaan altijd een geldige
        datum hebben, ongeacht wanneer het script wordt uitgevoerd
        """
        session_date = date.today() - timedelta(
            days=session[1]
        )

        add_session_service_layer(
            session[0],
            session_date.isoformat(),
            session[2],
            session[3]
        )

    print("Voorbeeldgegevens succesvol toegevoegd!")
    

if __name__ == "__main__":
    seed_database()
        
        
        
    