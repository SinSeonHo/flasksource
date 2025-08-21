from flask import Blueprint, redirect, url_for

# Blueprint("별칭", 현재실행되는 모듈명가져오기, url_prefix="/")   url_prefix(컨트롤러의 @RequestMapping("/경로") 같은개념)
bp = Blueprint("main", __name__, url_prefix="/")


@bp.route("/")
def index():
    return redirect(url_for("question.list"))
