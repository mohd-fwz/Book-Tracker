from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash,check_password_hash
from flask_login import UserMixin

db = SQLAlchemy()

class User(UserMixin,db.Model):
    id = db.Column(db.Integer,primary_key = True)
    username = db.Column(db.String(15),unique = True,nullable = False)
    email = db.Column(db.String(100),unique = True,nullable = False)
    password_hash = db.Column(db.String(128),nullable = False)

    books = db.relationship('Book',backref = 'owner',lazy = True)

    def set_password(self,password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self,password):
        return check_password_hash(self.password_hash,password)
    
class Book(db.Model):
    id = db.Column(db.Integer,primary_key = True)
    title = db.Column(db.String(100),nullable = False)
    author = db.Column(db.String(100),nullable = False)
    status = db.Column(db.String(20),default = "Unread")

    user_id = db.Column(db.Integer,db.ForeignKey('user.id'),nullable = False)

