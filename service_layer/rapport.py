# -*- coding: utf-8 -*-

import csv

from datetime import date

import settings

from service_layer.statistieken import get_games_sorted_by_playtime


def generate_report():

    statistics = get_games_sorted_by_playtime()

    settings.REPORTS_PATH.mkdir(
        parents=True,
        exist_ok=True
    )

    filename = f"gaming_report_{date.today().isoformat()}.csv"

    file_path = settings.REPORTS_PATH / filename

    fieldnames = [
        "game_id",
        "name",
        "platform",
        "minutes",
        "hours"
    ]

    with open(file_path, "w", newline="",
              encoding="utf-8-sig") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames,
            delimiter=";"
        )

        writer.writeheader()

        writer.writerows(statistics)

    return file_path