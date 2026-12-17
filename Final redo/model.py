from flask_sqlalchemy import SQLAlchemy
from flask_admin import Admin

db = SQLAlchemy()

admin = Admin()


class Users(db.Model):
    UserID = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), nullable=False)
    posts = db.relationship('Posts', backref='user', lazy=True)
    comments = db.relationship('Comments', backref='user', lazy=True)


class Posts(db.Model):
    PostID = db.Column(db.Integer, primary_key=True)
    UserID = db.Column(db.Integer, db.ForeignKey(
        'users.UserID'), nullable=False)
    postname = db.Column(db.String(1024), nullable=False)
    content = db.Column(db.String(2048), nullable=False)
    comments = db.relationship('Comments', backref='post', lazy=True)


class Comments(db.Model):
    CommentID = db.Column(db.Integer, primary_key=True)
    UserID = db.Column(db.Integer, db.ForeignKey(
        'users.UserID'), nullable=False)
    PostID = db.Column(db.Integer, db.ForeignKey(
        'posts.PostID'), nullable=False)
    comment = db.Column(db.String(2048), nullable=False)
