from flask import Blueprint, render_template

views = Blueprint("views",__name__)

@views.route("/welcome", methods=["GET" , "POST"])
def welcome():
    return render_template("WelcomePage.html")


@views.route("/home", methods=["GET" , "POST"])
def home():
    return render_template("HomePag.html")

@views.route("/rooms", methods=["GET" , "POST"])
def rooms():
    return render_template("Rooms.html")

@views.route("/about", methods=["GET" , "POST"])
def about():
    return render_template("About.html")