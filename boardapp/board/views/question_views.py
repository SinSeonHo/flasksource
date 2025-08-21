from flask import Blueprint, redirect, url_for, render_template, request, g, flash
from board.models import Question, Answer, User
from board.forms import QuestionForm, AnswerForm
from board import db
from datetime import datetime

# Blueprint("별칭", 현재실행되는 모듈명가져오기, url_prefix="/")
# url_prefix(컨트롤러의 @RequestMapping("/경로") 같은개념)
bp = Blueprint("question", __name__, url_prefix="/question")


@bp.route("/vote/<int:qid>/")
def vote(qid):
    # 질문하나찾기
    question = Question.query.get_or_404(qid)
    # 본인 작성글은 추천불가
    if g.user == question.user:
        flash("자추 ㄴㄴ")
    else:
        # 추천을 이미 누른 적이 있는지 확인
        if g.user not in question.voter:
            question.voter.append(g.user)
            db.session.commit()
        else:
            flash("이미 추천했습니다")
    return redirect(url_for("question.detail", qid=qid))


@bp.route("/remove/<int:qid>/")
def remove(qid):
    question = Question.query.get_or_404(qid)
    db.session.delete(question)
    db.session.commit()
    return redirect(url_for("question.list"))


@bp.route("/modify/<int:qid>/", methods=["GET", "POST"])
def modify(qid):
    question = Question.query.get_or_404(qid)
    if request.method == "POST":
        form = QuestionForm()
        if form.validate_on_submit():
            # 비교하기
            form.populate_obj(question)
            question.modify_date = datetime.now()
            db.session.commit()
            return redirect(url_for("question.detail", qid=qid))
    else:
        form = QuestionForm(obj=question)
    return render_template("question/form.html", form=form)


@bp.route("/create/", methods=["GET", "POST"])
def create():
    form = QuestionForm()
    if request.method == "POST" and form.validate_on_submit():
        question = Question(
            subject=form.subject.data,
            content=form.content.data,
            user=g.user,
            create_date=datetime.now(),
        )
        db.session.add(question)
        db.session.commit()
        return redirect(url_for("main.index"))

    return render_template("question/form.html", form=form)


@bp.route("/list/")
def list():
    # 페이지나누기
    # 페이지가져오기 ?page=1
    page = request.args.get("page", type=int, default=1)
    # 검색어 가져오기
    keyword = request.args.get("keyword", type=str, default="")

    question_list = Question.query.order_by(Question.create_date.desc())

    if keyword:
        # '%'+keyword+'%'
        search = "%%{}%%".format(keyword)
        # 질문제목, 내용, 답변내용, 답변작성자 검색기준
        sub_query = (
            db.session.query(Answer.question_id, Answer.content, User.username)
            .join(User, Answer.user_id == User.id)
            .subquery()
        )

        question_list = (
            question_list.join(User)
            .outerjoin(sub_query, sub_query.c.question_id == Question.id)
            .filter(
                Question.subject.ilike(search)
                | Question.content.ilike(search)
                | sub_query.c.content.ilike(search)
                | sub_query.c.username.ilike(search)
            )
            .distinct()
        )

    # 전체 리스트에 페이지나누기 적용
    question_list = question_list.paginate(page=page, per_page=10)

    return render_template(
        "question/list.html", question_list=question_list, page=page, keyword=keyword
    )


@bp.route("/detail/<int:qid>")
def detail(qid):
    question = Question.query.get_or_404(qid)
    form = AnswerForm()
    return render_template("question/detail.html", question=question, form=form)
