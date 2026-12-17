from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
from model import db, Users, Posts, Comments, admin
from flask_admin.contrib.sqla import ModelView
import os

# Create our Flask app object
app = Flask(__name__)

# Configure the flask app instance
CONFIG_TYPE = os.getenv('CONFIG_TYPE', default='config.DevelopmentConfig')
app.config.from_object(CONFIG_TYPE)

# Create an instance of SQLAlchemy as our db object
db.init_app(app)

admin.init_app(app)
admin.add_view(ModelView(Users, db.session, category="Users"))
admin.add_view(ModelView(Posts, db.session, category="Posts"))
admin.add_view(ModelView(Comments, db.session, category="Comments"))


# ==========================
# ROUTES
# ==========================

# Home page view


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/users/view')
def view_by_user():
    users = Users.query.all()
    return render_template('display_by_user.html', users=users)


@app.route('/users/view/<int:id>')
def view_user(id):
    user = Users.query.get_or_404(id)
    return render_template('view_user.html', user=user)


@app.route('/users/add', methods=['GET', 'POST'])
def add_user():
    if request.method == 'POST':
        new_user = Users(
            username=request.form['username'],
        )
        db.session.add(new_user)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('add_user.html')


@app.route('/posts/add', methods=['GET', 'POST'])
def add_post():
    users = Users.query.all()  # Students see querying with relationships
    if request.method == 'POST':
        new_post = Posts(
            postname=request.form['postname'],
            content=request.form['content'],
            UserID=request.form['userid']
        )
        db.session.add(new_post)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('add_post.html', users=users)


@app.route('/comment/add', methods=['GET', 'POST'])
def add_comment():
    users = Users.query.all()
    posts = Posts.query.all()
    if request.method == 'POST':
        new_comment = Comments(
            comment=request.form['comment'],
            PostID=request.form['postid'],
            UserID=request.form['userid']
        )
        db.session.add(new_comment)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('add_comment.html', users=users, posts=posts)

@app.route('/posts/view')
def view_posts():
    posts=Posts.query.all()
    users = Users.query.all()
    return render_template('view_post.html', posts=posts, users=users)

@app.route('/posts/view/<int:id>')
def view_specific_post(id):
    users = Users.query.all()
    post = Posts.query.get_or_404(id)
    comments = Comments.query.all()
    return render_template('view_specific_post.html', post=post, users=users, comments=comments)

@app.route('/posts/edit/<int:id>', methods=['GET', 'POST'])
def edit_post(id):
    if request.method=='POST':
        edited_post=Posts.query.filter_by(PostID=id).first()
        edited_post.postname=request.form.get('postname')
        edited_post.content=request.form.get('content')
        db.session.commit() 
        return redirect(url_for('view_specific_post', id=edited_post.PostID))
    post = Posts.query.get_or_404(id)
    users = Users.query.all()
    return render_template('edit_post.html', post=post, users=users)

@app.route('/OtherWorks')
def finishing_touch():
    return render_template('portfolio.html')


# Create DB and tables if they don't exist
with app.app_context():
    db.create_all()

# Run the app if this file is launched via Python (instead of flask run --debug)
if __name__ == '__main__':
    app.run(debug=True)
