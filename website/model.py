from . import db
from flask_login import UserMixin
from sqlalchemy.sql import func

class registration(db.Model, UserMixin):
    user_name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False, primary_key=True)
    password = db.Column(db.String(255), nullable=False)
    confirm_password = db.Column(db.String(255), nullable=False)
    id_number = db.Column(db.String(20), unique=True, nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    datecretaed = db.Column(db.DateTime(timezone=True), default=func.now())

class booking(db.Model, UserMixin):
    user_name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(50), nullable=False, unique=True, primary_key=True)
    phone_number = db.Column(db.String(20), nullable=False)
    id_number = db.Column(db.String(14), nullable=False)
    room_number = db.Column(db.String(10), nullable=False)
    bed_number = db.Column(db.String(10), unique=True, nullable=False)
    check_in = db.Column(db.Date, nullable=False)
    check_out = db.Column(db.Date, nullable=False)
    email_fk = db.Column(db.String(50), db.ForeignKey('registration.email'))

# class User(db.Model, UserMixin):
#     id = db.Column(db.Integer, primary_key=True)
#     email = db.Column(db.String(50), primary_key=True, nullable=False, unique=True)
#     password = db.Column(db.String(255), nullable=False)
#     email_fk = db.Column(db.Integer, db.ForeignKey('registration.id'))