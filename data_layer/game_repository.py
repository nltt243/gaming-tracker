# -*- coding: utf-8 -*-

from data_layer.database import make_connection
from domain.game import Game

#CREATE
def add_game(game):
    
    connection = make_connection()
    
    try:
        cursor = connection.cursor()
        
        query = """
            INSERT INTO game (name, genre, platform,
                              rating)
            VALUES (?, ?, ?, ?)
        """
        
        arguments = (
            game.name,
            game.genre,
            game.platform,
            game.rating)
        
        cursor.execute(query, arguments)
        
        connection.commit()
        
        game.game_id = cursor.lastrowid
        
        return game.game_id
    
    finally:
        connection.close()
    

    
#READ
def get_all_games():
    
    connection = make_connection()
    
    try:
        cursor = connection.cursor()
        
        query = """
            SELECT game_id, name, genre, platform, rating
            FROM game
            ORDER BY name
        """
        
        cursor.execute(query)
        
        #fetchall() haalt alle resultaten op
        results = cursor.fetchall()
        
        games = []
        
        for result in results:
           
            game = Game(
                result[0],
                result[1],
                result[2],
                result[3],
                result[4])
            
            games.append(game)
            
        return games
    
    finally:
        connection.close()
        

def get_one_game(game_id):
    
    connection = make_connection()
    
    try:
        cursor = connection.cursor()
        
        query = """
            SELECT game_id, name, genre, platform, rating
            FROM game
            WHERE game_id = ?
        """
        
        cursor.execute(query, (game_id,))

        #fetchone() haalt max 1 rij op
        result = cursor.fetchone()

        if result is not None:

            return Game(
                result[0],
                result[1],
                result[2],
                result[3],
                result[4]
            )

        return None

    finally:
        connection.close()
        

#UPDATE
def update_game(game):
    
    connection = make_connection()
    
    try:
        cursor = connection.cursor()
        
        query = """
            UPDATE game
            SET name = ?,
                genre = ?,
                platform = ?,
                rating = ?
            WHERE game_id = ?
        """
        
        arguments = (
            game.name,
            game.genre,
            game.platform,
            game.rating,
            game.game_id)
        
        cursor.execute(query, arguments)
        
        connection.commit()
        
        #True: game werd aangepast.
        #False: geen game met dat ID gevonden
        return cursor.rowcount > 0
    
    finally:
        connection.close()
        
        
#DELETE
def delete_game(game_id):
    
    connection = make_connection()
    
    try:
        cursor = connection.cursor()
        
        query = """
            DELETE FROM game
            WHERE game_id = ?
        """
        
        cursor.execute(query, (game_id,))
        
        connection.commit()
        
        return cursor.rowcount > 0
    
    finally:
        connection.close()
    
        
        
def search_games(search_term):

    connection = make_connection()

    try:
        cursor = connection.cursor()

        query = """
            SELECT game_id, name, genre, platform, rating
            FROM game
            WHERE name LIKE ?
                OR genre LIKE ?
                OR platform LIKE ?
            ORDER BY name
        """

        search_value = f"%{search_term}%"

        arguments = (
            search_value,
            search_value,
            search_value
        )

        cursor.execute(query, arguments)

        results = cursor.fetchall()

        games = []

        for result in results:
            game = Game(
                result[0],
                result[1],
                result[2],
                result[3],
                result[4]
            )

            games.append(game)

        return games

    finally:
        connection.close()
    