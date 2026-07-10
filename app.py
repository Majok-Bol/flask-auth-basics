from flask import Flask,render_template,url_for,request,redirect
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm
from wtforms import StringField,EmailField,PasswordField,SubmitField
from wtforms.validators import InputRequired,Email,EqualTo,Length
import os
from dotenv import load_dotenv
from flask_migrate import Migrate
load_dotenv()
app=Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"]=os.getenv("DATABASE_URL")
app.config["SECRET_KEY"]=os.getenv("CSRF_SECRET_KEY")
db=SQLAlchemy(app)
#handle database schema changes automatically with flask migrate
migrate=Migrate(app,db)
@app.route('/',methods=["POST","GET"])
def home():
    return render_template('home.html')
@app.route('/register',methods=["POST","GET"])
def register():
    #create instance of form class
    form=RegisterForm()
    if form.validate_on_submit():
        username=request.form["username"]
        email=request.form["email"]
        password=request.form["password"]
        #add user to the database
        user=Users(username=username,email=email,password=password)
        db.session.add(user)
        #save changes to the database
        db.session.commit()
        return redirect(url_for('login'))
    return render_template('register.html',form=form)
@app.route('/login',methods=["POST","GET"])
def login():
    form=LoginForm()
    if form.validate_on_submit():
        return redirect(url_for('dashboard'))
    return render_template('login.html',form=form)
@app.route('/logout',methods=["POST","GET"])
def logout():
    return render_template('logout.html')
@app.route('/dashboard',methods=["POST","GET"])
def dashboard():
    return render_template('dashboard.html')



#create register form
class RegisterForm(FlaskForm):
    #no input validation for username
    username=StringField("Username")
    #no validation for email
    email=EmailField("Email address")
    #no password strength checker
    password=PasswordField("Password")
    #no password match checking
    confirm_password=PasswordField("Confirm password")
    submit=SubmitField("Register")

#login form
class LoginForm(FlaskForm):
      username=StringField("Username")
      #no vaidation for password to confirm with one stored in the database
      password=PasswordField("Password")
      submit=SubmitField("Login")
#database model
class Users(db.Model):
    __tablename__="Users"
    id=db.Column(db.Integer,primary_key=True)
    #no unique constraint for username
    username=db.Column(db.String())
    #no unique constraint for email
    email=db.Column(db.String())
    #no length check for password
    password=db.Column(db.String())
if __name__=="__main__":
    app.run(debug=True)