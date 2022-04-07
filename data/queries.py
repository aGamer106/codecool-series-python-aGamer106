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


def get_shows_id(show_id):
    return data_manager.execute_select(
        """
        SELECT DISTINCT s.title, s.year, s.overview, s.trailer, CAST(ROUND(s.rating, 1) AS numeric) as rating, 
        ARRAY_AGG(g.name) as genres
        FROM shows s
        LEFT JOIN show_genres sg on s.id = sg.show_id
        LEFT JOIN genres g on sg.genre_id = g.id
        WHERE s.id = %(show_id)s
        GROUP BY s.overview, s.year, s.title, s.trailer, s.rating; 
        """, {"show_id": show_id}
    )


def get_seasons(season_id):
    return data_manager.execute_select(
        """
        SELECT s.title, s.overview
        FROM shows s
        INNER JOIN seasons s2 on s.id = s2.show_id
        INNER JOIN episodes e on s2.id = e.season_id
        WHERE s.id = %(season_id)s
        GROUP BY s.title, s.overview;
        """, {"season_id": season_id}
    )


def get_actors():
    return data_manager.execute_select(
        """
        SELECT a.name, a.birthday, a.id
        FROM actors a 
        ORDER BY a.birthday
        LIMIT 100;
        """
    )


def get_actors_details(actor_id):
    return data_manager.execute_select(
        """
        SELECT s.title
        FROM shows s
        LEFT JOIN show_characters sc on s.id = sc.show_id
        LEFT JOIN actors a ON sc.actor_id = a.id
        WHERE sc.actor_id = %(actor_id)s
        GROUP BY s.title
        """, {"actor_id": actor_id }
    )


def get_comedies():
    return data_manager.execute_select(
        """
        SELECT s.title, s.id
        FROM shows s
        INNER JOIN show_genres sg on s.id = sg.show_id
        INNER JOIN genres g on g.id = sg.genre_id
        WHERE g.name ILIKE 'comedy' AND EXTRACT(year FROM s.year)  < 1980;
        """

    )


def get_actors_from_shows(id):
    return data_manager.execute_select(
        """
        SELECT a.name
        FROM actors a
        INNER JOIN show_characters sc on a.id = sc.actor_id
        WHERE sc.show_id = %(id)s;   
        """, {"id": id}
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


