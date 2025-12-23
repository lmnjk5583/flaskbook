import venv
from flask import Flask, request, render_template

print(f'__name__: {__name__}')

app=Flask(__name__)

@app.route("/", endpoint='root')
def index():
    return "<p>안녕</p>"


@app.route("/tomorrow/<menu>")
def tomorrow(menu):
    return render_template("index.html", menu=menu)


# @app.route("/trans")'
@app.get("/trans")
def transGet():
    return "<p>교통현황 대시보드-GET방식</p>"


# @app.route("/trans2")
@app.post("/trans")
def transPost():
    return "<p>교통현황 대시보드-POST방식</p>"


@app.route("/hello")
def hello():
    name = request.args.get('name', 'christmas')
    return f"<p>hello {name}</p>"

# @app.route 데코레이터의 rule에 변수를 지정할 수 있다. 변수는 <변수명>
@app.route("/hello2/<height>,<a>")
def hello2(height,a):
    height = int(height)
    a=int(a)
    sum = height + a 
    return f"<p>hello   {sum}</p>"
