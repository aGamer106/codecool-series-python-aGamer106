from flask import Flask, render_template, url_for, request, blueprints
from data import queries
from flask_paginate import Pagination, get_page_parameter
import math
from dotenv import load_dotenv

load_dotenv()
app = Flask('codecool_series')

ROWS_PER_PAGE = 5


@app.route('/')
def index():
    shows = queries.get_shows()
    return render_template('index.html', shows=shows)


@app.route('/design')
def design():
    return render_template('design.html')


@app.route('/shows/most-rated')
def most_rated_shows():
    # page = request.args.get('page', 1, type=int)
    shows = queries.get_highest_rated_shows()
    return render_template('most_rated_shows.html', shows=shows)


@app.route('/show/<id>')
def get_show_id(show_id):
    shows = queries.get_shows_id(show_id)
    return render_template('show.html', shows=show_id)


def main():
    app.run(
        debug=True
    )


if __name__ == '__main__':
    main()
