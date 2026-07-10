from flask import Flask,render_template,url_for,request
from flask_sqlalchemy import SQLAlchemy
import os
from dotenv import load_dotenv
load_dotenv()
app=Flask(__name__)
dbase=app.config["SQLALCHEMY_DATABASE_URI"]=os.getenv("DATABASE_URL")
print("DB URL: ",dbase)
sk=app.config["SECRET_KEY"]=os.getenv("CSRF_SECRET_KEY")
print("SECRET KEY ",sk)
db=SQLAlchemy(app)

@app.route('/',methods=["POST","GET"])
def home():
    return render_template('home.html')
@app.route('/register',methods=["POST","GET"])
def register():
    return render_template('register.html')
@app.route('/login',methods=["POST","GET"])
def login():
    return render_template('login.html')

@app.route('/logout',methods=["POST","GET"])
def logout():
    return render_template('logout.html')
@app.route('/dashboard',methods=["POST","GET"])
def dashboard():
    return render_template('dashboard.html')
if __name__=="__main__":
    app.run(debug=True)