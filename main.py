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
    return render_template("most_rated_shows.html")


@app.route("/show/<id>")
def get_show_id(id):
    show_details = queries.get_shows_id(id)
    show_seasons = queries.get_seasons(id)
    return render_template('show.html',
                           show_details=show_details,
                           show_seasons=show_seasons)


@app.route("/actors/")
def display_actors():
    actors = queries.get_actors()
    # actor_details = queries.get_actor_details(actor_id)
    return render_template('actors.html',
                           actors=actors)


@app.route("/actors/<actor_id>")
def get_actors_by_id(actor_id):
    actor_details = queries.get_actors_details(actor_id)
    return jsonify(actor_details)


@app.route("/comedies-from-year")
def get_all_comedies():
    comedies = queries.get_comedies()
    return render_template("pa.html",
                           comedies=comedies)


@app.route("/comedies-from-year/<id>")
def get_actors(id):
    actors = queries.get_actors_from_shows(id)
    return jsonify(actors)


def main():
    app.run(
        debug=True
        )


if __name__ == "__main__":
    main()


# Create a page that displays all comedies released before 1980;
# clicking on a comedy's title will display all actors who starred in it, without refreshing the page.
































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
