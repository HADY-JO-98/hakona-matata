from flask import Blueprint, render_template , redirect , url_for, request, flash
from . import db
from .model import registration, booking
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash

auth = Blueprint("auth",__name__)

@auth.route("/register" , methods=["GET" , "POST"])
def register():
    if request.method=="POST":
        user_name = request.form.get('user_name')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        phone = request.form.get('phone')
        id_number = request.form.get('id_number')
        
        user_exists = registration.query.filter_by(email=email).first()
        if user_exists:
            flash('Email is in use.', category='error')
        elif password != confirm_password:
            flash('Password don\'t match!', category='error')
        else :
            new_user= registration(email=email,user_name=user_name,password=generate_password_hash(confirm_password, method='sha256'))
            db.session.add(new_user)
            db.session.commit()
            login_user(new_user, remember=True)
            flash('User created!')
            return redirect(url_for('view.home'))

    return render_template("REGister.html")

@auth.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get('email')
        password = request.form.get('password')

        if not email or not password:
            flash('Please provide both email and password', category='error')
        else:
            user = registration.query.filter_by(email=email).first()
            if user and check_password_hash(user.password, password):
                flash('Logged in!', category='success')
                login_user(user, remember=True)
                return redirect(url_for('views.home'))
            else:
                flash('Invalid email or password', category='error')

    return render_template("LOOgin.html")

@auth.route("/booking" , methods=["GET" , "POST"])
def booking():
    if request.method=="POST":
        user_name = request.form.get('user_name')
        email = request.form.get('email')
        phone_number = request.form.get('phone_number')
        id_number = request.form.get('id_number')
        room_number = request.form.get('room_number')
        bed_number = request.form.get('bed_number')
        check_in = request.form.get('check_in')
        check_out = request.form.get('check_out')
        
        user_exists = registration.query.filter_by(email=email).first()
        if user_exists:
            flash('Email is in use.', category='success')
            current_user= booking(email=email,user_name=user_name,phone_number=phone_number,id_number=id_number,room_number=room_number,bed_number=bed_number,check_in=check_in,check_out=check_out)
            db.session.add(current_user)
            db.session.commit()
            login_user(current_user, remember=True)
            flash('User have booked a bed!')
            return redirect(url_for('view.home'))
        
    return render_template("Booking.html")

@auth.route('/logout')
@login_required
def logout():
    logout_user(current_user)
    return redirect(url_for("view.welcome"))