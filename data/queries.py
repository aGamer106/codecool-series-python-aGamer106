from data import data_manager


def get_shows():
    return data_manager.execute_select(
        'SELECT id, title '
        'FROM shows;'
    )


def get_highest_rated_shows():
    return data_manager.execute_select(
        'SELECT id, title, CAST(ROUND(rating, 1) AS numeric) as rating, year, runtime, trailer '
        'FROM shows '
        'ORDER BY rating DESC LIMIT 15;'
    )


def get_shows_id(show_id):
    return data_manager.execute_select(
        'SELECT id, title '
        'FROM shows '
        'INNER JOIN show_genres sg on shows.id = sg.show_id '
        'WHERE genre_id = show_id', {'id': show_id}
    )