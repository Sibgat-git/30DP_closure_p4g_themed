from flask import Flask,render_template,redirect,request
import os
from similarity_check import similarity_check as sc
app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/similarity', methods = ["GET","POST"])
def similarity():
    score = None

    if request.method == "POST":
        text1 = request.form.get('text1')
        text2 = request.form.get('text2')
        score = sc(text1,text2)

    return render_template('similarity.html', score=score)


if __name__ == '__main__':
    port = int(os.environ.get("PORT",5000))
    app.run(debug=True,host='0.0.0.0',port = port)