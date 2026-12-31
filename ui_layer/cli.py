# -*- coding: utf-8 -*-
import sqlite3
from datetime import date

from domain.exceptions import GameHasSessionsError

from service_layer import game_service
from service_layer import speelsessie_service
from service_layer import statistieken
from service_layer import rapport

def read_text(message):

    while True:

        value = input(message).strip()

        if value:
            return value

        print("Dit veld mag niet leeg zijn.")
        
        
def show_main_menu():

    print("\n========== GAMING TRACKER ==========")
    print("1. Games beheren")
    print("2. Speelsessies beheren")
    print("3. Statistieken bekijken")
    print("4. CSV-rapport genereren")
    print("0. Afsluiten")
    print("====================================")
    
    
def add_game_ui():

    print("\n--- Game toevoegen ---")

    name = read_text("Naam: ")
    genre = read_text("Genre: ")
    platform = read_text("Platform: ")
    rating = int(input("Beoordeling (0-10): "))

    game_id = game_service.add_game_service_layer(name, genre, platform, rating)

    print(f"Game succesvol toegevoegd! ID: {game_id}")
    
    

def show_games():

    print("\n--- Alle games ---")

    games = game_service.get_all_games_service_layer()

    if not games:
        print("Er zijn nog geen games.")
        return

    for game in games:
        print(game)
        
        

def search_games():

    print("\n--- Games zoeken ---")

    search_term = read_text("Naam, genre of platform: ")

    games = game_service.find_games(search_term)

    if not games:
        print("Geen games gevonden.")
        return

    for game in games:
        print(game)
        
        

def update_game_ui():

    show_games()

    game_id = int(input("\nID van de game: "))

    game = game_service.get_game_by_id(game_id)

    print(f"Huidige gegevens: {game}")

    name = read_text("Nieuwe naam: ")
    genre = read_text("Nieuw genre: ")
    platform = read_text("Nieuw platform: ")
    rating = int(input("Nieuwe beoordeling: "))

    game_service.update_game(
        game_id, name, genre, platform, rating
    )

    print("Game succesvol aangepast!")
    
    
    
def delete_game_ui():

    show_games()

    game_id = int(input("\nID van de game: "))

    game = game_service.get_game_by_id(game_id)

    print(game)

    confirmation = input("Game verwijderen? (j/n): ")

    if confirmation.lower() == "j":

        game_service.delete_game_service_layer(game_id)

        print("Game succesvol verwijderd!")

    else:
        print("Verwijdering geannuleerd.")
        
        
        
def game_menu():

    while True:

        print("\n========== GAMES ==========")
        print("1. Game toevoegen")
        print("2. Alle games bekijken")
        print("3. Games zoeken")
        print("4. Game aanpassen")
        print("5. Game verwijderen")
        print("0. Terug naar hoofdmenu")

        choice = input("Maak een keuze: ")

        try:

            if choice == "1":
                add_game_ui()

            elif choice == "2":
                show_games()

            elif choice == "3":
                search_games()

            elif choice == "4":
                update_game_ui()

            elif choice == "5":
                delete_game_ui()

            elif choice == "0":
                break

            else:
                print("Ongeldige keuze.")
                
        except GameHasSessionsError as error:
            print(f"Fout: {error}")
                
        except ValueError as error:
            print(f"Fout: {error}")
            
        except sqlite3.IntegrityError:
            print("Actie niet mogelijk door een databaseconstraint.")
            
        except sqlite3.Error as error:
            print(f"Databasefout: {error}")
            
            
            

def add_session_ui():

    print("\n--- Speelsessie toevoegen ---")

    show_games()

    game_id = int(input("Game ID: "))

    session_date = input("Datum (YYYY-MM-DD, leeg = vandaag): ")

    if session_date == "":
        session_date = date.today().isoformat()

    duration_minutes = int(input("Speelduur in minuten: "))

    remark = input("Opmerking (optioneel): ")

    session_id = speelsessie_service.add_session_service_layer(
        game_id, 
        session_date, 
        duration_minutes,
        remark)

    print(f"Speelsessie toegevoegd! ID: {session_id}")
    
    
    
def show_sessions():

    print("\n--- Alle speelsessies ---")

    sessions = speelsessie_service.get_all_sessions_service_layer()

    if not sessions:
        print("Er zijn nog geen speelsessies.")
        return

    for session in sessions:
        print(session)
        
        
def show_sessions_by_game():

    show_games()

    game_id = int(input("Game ID: "))

    sessions = speelsessie_service.get_sessions_by_game(
        game_id
    )

    if not sessions:
        print("Geen speelsessies gevonden.")
        return

    for session in sessions:
        print(session)
        
        
def update_session_ui():

    show_sessions()

    session_id = int(input("Sessie ID: "))

    session = speelsessie_service.get_session_by_id(
        session_id
    )

    print(f"Huidige gegevens: {session}")

    show_games()

    game_id = int(input("Nieuw Game ID: "))

    date = input("Nieuwe datum (YYYY-MM-DD): ")

    duration_minutes = int(input("Nieuwe speelduur: "))

    remark = input("Nieuwe opmerking: ")

    speelsessie_service.update_session_service_layer(
        session_id, 
        game_id, 
        date, 
        duration_minutes,
        remark)

    print("Speelsessie succesvol aangepast!")
    
    

def delete_session_ui():

    show_sessions()

    session_id = int(input("Sessie ID: "))

    session = speelsessie_service.get_session_by_id(
        session_id
    )

    print(session)

    confirmation = input("Sessie verwijderen? (j/n): ")

    if confirmation.lower() == "j":

        speelsessie_service.delete_session_service_layer()

        print("Speelsessie succesvol verwijderd!")

    else:
        print("Verwijdering geannuleerd.")
        
        
        
def session_menu():

    while True:

        print("\n======= SPEELSESSIES =======")
        print("1. Speelsessie toevoegen")
        print("2. Alle speelsessies bekijken")
        print("3. Speelsessies per game bekijken")
        print("4. Speelsessie aanpassen")
        print("5. Speelsessie verwijderen")
        print("0. Terug naar hoofdmenu")

        choice = input("Maak een keuze: ")
        
        
        try:

            if choice == "1":
                add_session_ui()

            elif choice == "2":
                show_sessions()

            elif choice == "3":
                show_sessions_by_game()

            elif choice == "4":
                update_session_ui()

            elif choice == "5":
                delete_session_ui()

            elif choice == "0":
                break

            else:
                print("Ongeldige keuze.")
                
                
        except ValueError as error:
            print(f"Fout: {error}")
            
            
        except sqlite3.IntegrityError:
            print("Ongeldige gegevens voor de database.")
            
        except sqlite3.Error as error:
            print(f"Databasefout: {error}")
            
            

def show_statistics():

    print("\n========== STATISTIEKEN ==========")

    print(f"Aantal games: {statistieken.get_game_count()}")

    print(f"Aantal sessies: {statistieken.get_session_count()}")

    print(
        f"Totale speeltijd: "
        f"{statistieken.get_total_playtime()} minuten"
    )

    print(
        f"Totale speeltijd: "
        f"{statistieken.get_total_hours():.2f} uur"
    )

    print(
        f"Gemiddelde sessie: "
        f"{statistieken.get_average_session_duration():.2f} minuten"
    )

    most_played = statistieken.get_most_played_game()

    if most_played is not None:

        print(f"Meest gespeelde game: {most_played['name']}")

    else:
        print("Nog geen games gespeeld.")

    print("\n--- Ranking ---")

    for game in statistieken.get_games_sorted_by_playtime():

        print(f"{game['name']}: {game['hours']:.2f} uur")
        
        
def export_report():

    file_path = rapport.generate_report()

    print("\nRapport succesvol gegenereerd!")

    print(f"Locatie: {file_path}")
    
    
    
def run_menu():

    while True:

        show_main_menu()

        choice = input("Maak een keuze: ")
        
        try:

            if choice == "1":
                game_menu()

            elif choice == "2":
                session_menu()

            elif choice == "3":
                show_statistics()

            elif choice == "4":
                export_report()

            elif choice == "0":

                print("Bedankt voor het gebruiken van Gaming Tracker!")

                break

            else:
                print("Ongeldige keuze.")
                
                
        except ValueError as error:
            print(f"Fout: {error}")
            
        except sqlite3.Error as error:
            print(f"Databasefout: {error}")
            
        except OSError as error:
            print(f"Bestandsfout: {error}")
            