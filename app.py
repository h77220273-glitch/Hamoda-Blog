from flask import Flask,render_template,session,request,redirect,flash,get_flashed_messages
import os
from flask_migrate import Migrate
from config import db
from flask_login import login_required,login_user,logout_user,current_user,LoginManager

app = Flask(__name__)
login_manager = LoginManager()
login_manager.login_view = 'signin'


app.config["SECRET_KEY"]='hello'


basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///'+os.path.join(basedir,'data.sqlite')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False

db.init_app(app)
login_manager.init_app(app)
Migrate(app,db)

from models import User,Blog

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

app.config['UPLOAD_FOLDER'] = os.path.join(app.root_path, 'static', 'uploads')
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)



@app.route('/')
def index():
    return render_template('index.html')

@app.route('/account/create',methods=['GET','POST'])
def createacc():
    if request.method == 'POST':
        name= request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        user= User(name,email,password)
        db.session.add(user)
        db.session.commit()
        flash('Your Account Created',category='Acc')
        return redirect('/account/signin')
    return render_template('signup.html')

@app.route('/account/signin',methods=['GET',"POST"])
def signin():
    if request.method=="POST":
        email = request.form.get('email')
        password = request.form.get('password')
        user = User.query.filter_by(email=email).first()
        if user and user.check(password):
            login_user(user)
            return redirect('/myaccount')
        else:
            return "Invalid credentials"
    return render_template('signin.html')

@app.route('/myaccount')
@login_required
def myaccount():
    user = current_user
    blog = Blog.query.filter_by(user_id=user.id).all()
    return render_template('myaccount.html',user=user,blogs=blog)
   
@app.route('/profile/<id>')
def profile(id):
    user=User.query.get(id)
    blog = Blog.query.filter_by(user_id=id)
    return render_template('profile.html',user=user,blog=blog)

@app.route('/user/<user_id>/post',methods=["POST",'GET'])
@login_required
def post(user_id):
    title = request.form.get('title')
    content = request.form.get('content')
    blog = Blog(user_id,title,content)
    db.session.add(blog)
    db.session.commit()
    return redirect(f'/profile/{user_id}')

@app.route('/blogs')
def blogs():
    blog = Blog.query.all()
    return render_template('blogs.html',blogs=blog)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect('/')

@app.route('/delete/blog/<blog_id>',methods=["POST","GET"])
def delete_blog(blog_id):
    blog = Blog.query.get(blog_id)
    db.session.delete(blog)
    db.session.commit()
    return redirect('/myaccount')    



if __name__=='__main__':
    app.run(host='0.0.0.0',port='5000')