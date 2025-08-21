from flask import Blueprint, redirect, url_for, render_template, request, g, flash
from board.models import Answer, Question
from board.forms import AnswerForm
from board import db
from datetime import datetime

# Blueprint("별칭", 현재실행되는 모듈명가져오기, url_prefix="/")
# url_prefix(컨트롤러의 @RequestMapping("/경로") 같은개념)
bp = Blueprint("answer", __name__, url_prefix="/answer")


@bp.route("/vote/<int:aid>/")
def vote(aid):
    # 질문하나찾기
    answer = Answer.query.get_or_404(aid)
    # 본인 작성글은 추천불가
    if g.user == answer.user:
        flash("자추 ㄴㄴ")
    else:
        # 추천을 이미 누른 적이 있는지 확인
        if g.user not in answer.voter:
            answer.voter.append(g.user)
            db.session.commit()
        else:
            flash("이미 추천했습니다")
    # return redirect(url_for("question.detail", qid=answer.question.id))
    return redirect(
        "{}#answer_{}".format(
            url_for("question.detail", qid=answer.question.id), answer.id
        ),
    )


@bp.route("/remove/<int:aid>/")
def remove(aid):
    answer = Answer.query.get_or_404(aid)
    qid = answer.question.id
    db.session.delete(answer)
    db.session.commit()
    return redirect(url_for("question.detail", qid=qid))


@bp.route("/modify/<int:aid>/", methods=["GET", "POST"])
def modify(aid):
    answer = Answer.query.get_or_404(aid)
    if request.method == "POST":
        form = AnswerForm()
        if form.validate_on_submit():
            # 비교하기
            form.populate_obj(answer)
            answer.modify_date = datetime.now()
            db.session.commit()
            # return redirect(url_for("question.detail", qid=answer.question.id))
            return redirect(
                "{}#answer_{}".format(
                    url_for("question.detail", qid=answer.question.id), answer.id
                )
            )
    else:
        form = AnswerForm(obj=answer)
    return render_template("question/answer_form.html", form=form)


@bp.route("/create/<int:qid>", methods=["POST"])
def create(qid):
    form = AnswerForm()
    # 답변과 연관된 질문 찾기
    question = Question.query.get_or_404(qid)
    if request.method == "POST" and form.validate_on_submit():
        # 사용자가 작성한 답변 가져오기
        content = request.form["content"]
        answer = Answer(content=content, create_date=datetime.now(), user=g.user)
        # question을 통해서 answer 삽입 db.session.add(answer) 와 동일
        question.answer_set.append(answer)
        db.session.commit()
        # return redirect(url_for("question.detail", qid=qid))
        return redirect(
            "{}#answer_{}".format(url_for("question.detail", qid=qid), answer.id)
        )

    return render_template("question/detail.html", question=question, form=form)
