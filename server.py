from flask import Flask, render_template
import random
import datetime
import requests

app = Flask(__name__)

@app.route('/')
def home():
    random_num = random.randint(1, 10)
    current_date = datetime.datetime.now()
    current_year = current_date.year

    #because render_template receives unlimited kwargs, we can name the kwarg whatever we want.
    return render_template("index.html", num=random_num, year=current_year)

@app.route("/guess/<string:name>")
def guess(name):
    age_response = requests.get(f"https://api.agify.io?name={name}")
    gen_response = requests.get(f"https://api.genderize.io?name={name}")

    return render_template("index2.html", name=name.title(),
                           gender= gen_response.json()["gender"],
                           age= age_response.json()["age"])

@app.route("/blog/<num>")
def get_blog(num):
    #we created an API and called it here (fake api via npoint.io)
    blog_url = "https://api.npoint.io/c213fadb24aafc6e7294"
    response = requests.get(blog_url)
    all_posts = response.json()
    return render_template("blog.html", posts=all_posts)




if __name__ == "__main__":
    app.run(debug=True)


