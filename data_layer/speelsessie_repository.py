# -*- coding: utf-8 -*-
from data_layer.database import make_connection
from domain.speelsessie import Speelsessie


#CREATE
def add_gamesession(session):

    connection = make_connection()

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO speelsessie
            (game_id, date, duration_minutes, remark)
            VALUES (?, ?, ?, ?)
        """

        arguments = (
            session.game_id,
            session.date,
            session.duration_minutes,
            session.remark
        )

        cursor.execute(query, arguments)

        connection.commit()

        session.session_id = cursor.lastrowid

        return session.session_id

    finally:
        connection.close()
        
        
        
#READ
def get_all_gamesessions():

    connection = make_connection()

    try:
        cursor = connection.cursor()

        query = """
            SELECT session_id, game_id, date,
                   duration_minutes, remark
            FROM speelsessie
            ORDER BY date DESC
        """

        cursor.execute(query)

        results = cursor.fetchall()

        sessions = []

        for result in results:

            session = Speelsessie(
                result[0],
                result[1],
                result[2],
                result[3],
                result[4]
            )

            sessions.append(session)

        return sessions

    finally:
        connection.close()
        
        
def get_one_gamesession(session_id):

    connection = make_connection()

    try:
        cursor = connection.cursor()

        query = """
            SELECT session_id, game_id, date,
                   duration_minutes, remark
            FROM speelsessie
            WHERE session_id = ?
        """

        cursor.execute(query, (session_id,))

        row = cursor.fetchone()

        if row is not None:

            return Speelsessie(
                row[0],
                row[1],
                row[2],
                row[3],
                row[4]
            )

        return None

    finally:
        connection.close()
        

def get_sessions_of_one_game(game_id):

    connection = make_connection()

    try:
        cursor = connection.cursor()

        query = """
            SELECT session_id, game_id, date,
                   duration_minutes, remark
            FROM speelsessie
            WHERE game_id = ?
            ORDER BY date DESC
        """

        cursor.execute(query, (game_id,))

        results = cursor.fetchall()

        sessions = []

        for result in results:

            session = Speelsessie(
                result[0],
                result[1],
                result[2],
                result[3],
                result[4]
            )

            sessions.append(session)

        return sessions

    finally:
        connection.close()
        
        
#UPDATE
def update_gamesession(session):

    connection = make_connection()

    try:
        cursor = connection.cursor()

        query = """
            UPDATE speelsessie
            SET game_id = ?,
                date = ?,
                duration_minutes = ?,
                remark = ?
            WHERE session_id = ?
        """

        arguments = (
            session.game_id,
            session.date,
            session.duration_minutes,
            session.remark,
            session.session_id
        )

        cursor.execute(query, arguments)

        connection.commit()

        return cursor.rowcount > 0

    finally:
        connection.close()  



#DELETE
def delete_gamesession(session_id):

    connection = make_connection()

    try:
        cursor = connection.cursor()

        query = """
            DELETE FROM speelsessie
            WHERE session_id = ?
        """

        cursor.execute(query, (session_id,))

        connection.commit()

        return cursor.rowcount > 0

    finally:
        connection.close()