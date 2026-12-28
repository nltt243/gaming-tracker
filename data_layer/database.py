# -*- coding: utf-8 -*-

import sqlite3
import settings

def make_connection():
    settings.DATABASE_PATH.parent.mkdir(
        parents=True, exist_ok=True)
    
    #maakt verbinding met database
    connection = sqlite3.connect(settings.DATABASE_PATH)
    
    #activeert controle van FK in SQLite.
    #Hierdoor kunnen we bijvoorbeeld geen speelsessie 
    #toevoegen voor een game die niet bestaat
    connection.execute("PRAGMA foreign_keys = ON")
    
    return connection

#Tabellen aanmaken
def initialisate_database():
    connection = make_connection()
    
    try: 
        
        cursor = connection.cursor()
        
        cursor.execute("""
                       CREATE TABLE IF NOT EXISTS Game (
                          game_id INTEGER PRIMARY KEY,
                          name TEXT NOT NULL,
                          genre TEXT NOT NULL,
                          platform TEXT NOT NULL,
                          rating INTEGER NOT NULL
                              CHECK(rating BETWEEN 0 AND 10)
                              )
                       """)
                       
        cursor.execute("""
                      CREATE TABLE IF NOT EXISTS speelsessie (
                          session_id INTEGER PRIMARY KEY AUTOINCREMENT,
                          game_id INTEGER NOT NULL,
                          date TEXT NOT NULL,
                          duration_minutes INTEGER NOT NULL,
                          remark TEXT,
                          FOREIGN KEY (game_id) REFERENCES Game(game_id) )
                         """)
                       
                      
                       
        connection.commit()
        
    finally: 
        connection.close()
        