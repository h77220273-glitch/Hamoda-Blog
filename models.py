from config import db
from werkzeug.security import check_password_hash,generate_password_hash
from flask_login import UserMixin


class User(db.Model,UserMixin):
    id = db.Column(db.Integer,primary_key=True)
    name = db.Column(db.Text)
    email = db.Column(db.Text,unique=True)
    password = db.Column(db.Text)
    blogs = db.relationship('Blog',back_populates='user')
    def __init__(self,name,email,password):
        self.name=name
        self.email=email
        self.password=generate_password_hash(password)
    def check(self,checking):
        return check_password_hash(self.password,checking)


class Blog(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    user_id = db.Column(db.Integer,db.ForeignKey('user.id'))
    title = db.Column(db.Text)
    content = db.Column(db.Text)
    user = db.relationship('User',back_populates='blogs')
    def __init__(self,user_id,title,content):
        self.user_id=user_id
        self.title=title
        self.content=content
        