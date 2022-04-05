from data import data_manager


def get_shows():
    return data_manager.execute_select("SELECT id, title " "FROM shows;")


def get_highest_rated_shows(page):
    return data_manager.execute_select(
        """
        SELECT string_agg(g.name, ', '  ORDER BY g.name) AS genres, shows.homepage, shows.id, title, 
        CAST(ROUND(rating, 1) AS numeric) as rating, year, runtime, trailer 
        FROM shows 
        INNER JOIN show_genres ON shows.id = show_genres.show_id 
        INNER JOIN genres g on g.id = show_genres.genre_id 
        GROUP BY shows.id
        ORDER BY rating DESC 
        LIMIT 15
        OFFSET 15 * %(page)s;""",
        {"page": int(page) - 1},
    )


def get_shows_id():
    return data_manager.execute_select(
        """
        SELECT id, title
        FROM shows
        INNER JOIN show_genres sg on shows.id = sg.show_id
        WHERE genre_id = show_id;
        """

        # "SELECT id, title"
        # "FROM shows "
        # "INNER JOIN show_genres sg on shows.id = sg.show_id "
        # "WHERE genre_id = show_id",
        # {"id": show_id},
    )


# def get_all_comedies():
#     return data_manager.execute_select(
#         "SELECT s.title, EXTRACT(year FROM s.year) as year FROM shows s INNER JOIN show_genres sg on s.id = sg.show_id "
#         "INNER JOIN genres g on g.id = sg.genre_id WHERE g.name ILIKE 'comedy' AND EXTRACT(year FROM s.year) <= 2004"
#     )
#
#
# def get_all_shows_from_a_year(year):
#     return data_manager.execute_select(
#         "SELECT s.title FROM shows s WHERE EXTRACT(year FROM year) = %(year)s", {"year": year}
#     )


def get_actors_by_id(show_id):
    return data_manager.execute_select(
        """
        SELECT show_id, actors.name AS actors
        FROM shows 
        INNER JOIN show_characters sc on shows.id = sc.show_id
        INNER JOIN actors a on a.id = sc.actor_id
        WHERE shows.id = {show_id}
        GROUP BY actors.name, show_id
        ORDER BY COUNT(show_id)
        LIMIT 3;
        """
    )


def get_seasons_by_id(show_id):
    return data_manager.execute_select(
        f'''SELECT shows.id AS show_id,
        shows.title AS show_name,
        seasons.*
        FROM shows
        INNER JOIN seasons ON seasons.show_id = shows.id
        WHERE shows.id = {show_id}
        GROUP BY 1, 2, 3
        ORDER BY 2
        '''
    )

