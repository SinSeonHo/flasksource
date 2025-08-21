from flask import Flask, render_template, request, redirect

app = Flask(__name__)


@app.route("/")  # 자바의 @GetMapping("/") 과 같은역할
def index():
    return "Hello!!!"


@app.route(
    "/create", methods=["GET", "POST"]
)  # 자바의 @GetMapping("/create") 과 같은역할
def create():
    # return "Create"
    if request.method == "GET":
        return render_template("create.html")
    else:
        name = request.form["name"]
        print(f"name {name}")
    return redirect("/")


@app.route("/read/<int:post_id>")  # 자바의 @GetMapping("/read/{post_id}") 과 같은역할
def read(post_id):
    return f"Read {post_id}"
