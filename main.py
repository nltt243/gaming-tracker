print("bestand wordt uitgevoerd")


from data_layer.database import initialize_database

from ui_layer.cli import run_menu





def main(): 
    print("Main wordt uitgevoerd")
    

    initialize_database()
    
    
    run_menu()
    


if __name__ == "__main__":
    main()
    