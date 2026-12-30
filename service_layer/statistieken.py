# -*- coding: utf-8 -*-
from service_layer.game_service import get_all_games_service_layer
from service_layer.speelsessie_service import get_all_sessions_service_layer

def get_total_playtime():

    sessions = get_all_sessions_service_layer()

    total = 0

    for session in sessions:
        total += session.duration_minutes

    return total


def get_total_hours():

    return get_total_playtime() / 60


def get_game_count():

    games = get_all_games_service_layer()

    return len(games)


def get_session_count():

    sessions = get_all_sessions_service_layer()

    return len(sessions)


def get_average_session_duration():

    count = get_session_count()

    if count == 0:
        return 0

    return get_total_playtime() / count


def get_playtime_per_game():

    games = get_all_games_service_layer()
    sessions = get_all_sessions_service_layer()

    statistics = []

    for game in games:

        total = 0

        for session in sessions:

            if session.game_id == game.game_id:
                total += session.duration_minutes

        statistics.append({
            "game_id": game.game_id,
            "name": game.name,
            "platform": game.platform,
            "minutes": total,
            "hours": round(total / 60, 2)
        })

    return statistics


def get_most_played_game():

    statistics = get_playtime_per_game()

    if not statistics:
        return None

    most_played = max(
        statistics,
        key=lambda game: game["minutes"]
    )

    if most_played["minutes"] == 0:
        return None

    return most_played


def get_games_sorted_by_playtime():

    statistics = get_playtime_per_game()

    return sorted(
        statistics,
        key=lambda game: game["minutes"],
        reverse=True
    )