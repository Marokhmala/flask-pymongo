from flask import Blueprint, render_template
from models.movie_model import *


movie_bp = Blueprint("movies", __name__)


@movie_bp.route("/")
def home():

    movies = get_movies()

    count = get_count()

    avg_duration = get_average_duration()


    return render_template(
        "index.html",
        movies=movies,
        count=count,
        avg_duration=avg_duration
    )