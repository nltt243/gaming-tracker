# -*- coding: utf-8 -*-
from datetime import date

from domain.speelsessie import Speelsessie

from service_layer.game_service import get_game_by_id

from data_layer.speelsessie_repository import (
    add_gamesession,
    get_all_gamesessions,
    get_one_gamesession,
    get_sessions_of_one_game,
    update_gamesession,
    delete_gamesession
)


def validate_session(session):

    get_game_by_id(session.game_id)

    if not isinstance(session.duration_minutes, int):
        raise ValueError("De speelduur moet een geheel getal zijn.")

    if session.duration_minutes <= 0:
        raise ValueError("De speelduur moet groter zijn dan 0.")

    try:
        session_date = date.fromisoformat(session.date)

    except ValueError:
        raise ValueError("Gebruik het datumformaat YYYY-MM-DD.")

    if session_date > date.today():
        raise ValueError("De datum mag niet in de toekomst liggen.")

    session.date = session_date.isoformat()
    
    
    
def add_session_service_layer(game_id, date, duration_minutes, remark=""):

    session = Speelsessie(
        None,
        game_id,
        date,
        duration_minutes,
        remark
    )

    validate_session(session)

    return add_gamesession(session)



def get_all_sessions_service_layer():

    return get_all_gamesessions()


def get_session_by_id(session_id):

    session = get_one_gamesession(session_id)

    if session is None:
        raise ValueError("Speelsessie niet gevonden.")

    return session



def get_sessions_by_game(game_id):

    get_game_by_id(game_id)

    return get_sessions_of_one_game(game_id)


def update_session_service_layer(session_id, game_id, date,
                   duration_minutes, remark=""):

    session = get_session_by_id(session_id)

    session.game_id = game_id
    session.date = date
    session.duration_minutes = duration_minutes
    session.remark = remark

    validate_session(session)

    return update_gamesession(session)



def delete_session_service_layer(session_id):

    get_session_by_id(session_id)

    return delete_gamesession(session_id)