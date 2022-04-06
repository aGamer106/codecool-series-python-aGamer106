from flask import Flask, render_template, url_for, request, blueprints, jsonify
from data import queries
from flask_paginate import Pagination, get_page_parameter
import math
from dotenv import load_dotenv

load_dotenv()
app = Flask("codecool_series")

ROWS_PER_PAGE = 5


@app.route("/")
def index():
    shows = queries.get_shows()
    return render_template("index.html", shows=shows)


@app.route("/design")
def design():
    return render_template("design.html")


@app.route("/shows/api/example/<page>")
def get_data_from_database(page):
    return {"data": queries.get_highest_rated_shows(page)}


@app.route("/shows/most-rated", methods=["GET", "POST"])
def most_rated_shows():
    # page = request.args.get('page', 1, type=int)
    return render_template("most_rated_shows.html")


@app.route("/show/<id>")
def get_show_id(id):
    # actors = queries.get_actors_by_id(show_id)
    # seasons = queries.get_seasons_by_id(show_id)
    # details = queries.get_show_details(show_id)
    # genres = queries.get_genre_by_id(show_id)
    show_details = queries.get_shows_id(id)
    show_seasons = queries.get_seasons(id)
    return render_template('show.html',
                           show_details=show_details,
                           show_seasons=show_seasons)


@app.route("/actors")
def get_all_actors():
    actors = queries.get_actors()
    return render_template('actors.html',
                           actors=actors)


def main():
    app.run(debug=True)


if __name__ == "__main__":
    main()


































# @app.route('/all-comedies')
# def get_all_comedies():
#     query = queries.get_all_comedies()
#     return render_template('test.html', comedies=query)


# @app.route('/shows-from-year/<year>')
# def get_shows_per_year(year):
#     query = queries.get_all_shows_from_a_year(year)
#     return jsonify(query)


# create a query to gather all the shows form a year

# create a page that displays all comedies up to 1967;

# clicking on films.title should display without refreshing
# all films released that year
