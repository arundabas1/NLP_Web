from flask import Flask, render_template, request, redirect
from api import extract_entities, analyze_sentiment
from api import detect_abuse

from db import Database

app= Flask(__name__)

dbo = Database()

@app.route('/')
def index():
    return render_template('login.html')

@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/perform_registration', methods=['post'])
def perform_registration():
    name = request.form.get('user_ka_name')
    email = request.form.get('user_ka_email')
    password = request.form.get('user_ka_password')

    response = dbo.insert(name, email, password)

    if response:
        return render_template('login.html', message='Registration Successful. Login to Proceed')
    else:
        return render_template('register.html', message='Email Already Exists')

@app.route('/perform_login', methods=['post'])
def perform_login():
    email = request.form.get('user_ka_email')
    password = request.form.get('user_ka_password')

    response = dbo.search(email,password)
    if response:
        return redirect('/profile')
    else:
        return render_template('login.html',message='Incorrect email/password')

@app.route('/profile')
def profile():
    return render_template('profile.html')

@app.route('/ner')
def ner():
    return render_template('ner.html')

@app.route('/sentiment_analysis')
def sentiment_analysis():
    return render_template('sentiment.html')

@app.route('/perform_ner', methods=['post'])
def perform_ner():
    text = request.form.get('ner_text')
    result = extract_entities(text)
    return render_template('ner.html', result=result, input_text=text)

@app.route('/perform_sentiment_analysis',methods=['post'])
def perform_sentiment_analysis():
    text=request.form.get('sentiment_text')
    result = analyze_sentiment(text)
    return render_template('sentiment.html', result=result, input_text=text)

@app.route('/abuse_detection')
def abuse_detection():
    return render_template('abuse.html')

@app.route('/perform_abuse_detection', methods=['post'])
def perform_abuse_detection():
    text = request.form.get('abuse_text')
    result = detect_abuse(text)
    return render_template('abuse.html', result=result, input_text=text)


app.run(debug=True)
