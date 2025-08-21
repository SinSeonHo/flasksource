# entity와 같은 개념

from board import db
from sqlalchemy import text


# 추천 : M:N
question_voter = db.Table(
    "question_voter",
    db.Column(
        "user_id",
        db.Integer,
        db.ForeignKey("user.id", ondelete="CASCADE"),
        primary_key=True,
    ),
    db.Column(
        "question_id",
        db.Integer,
        db.ForeignKey("question.id", ondelete="CASCADE"),
        primary_key=True,
    ),
)

# 답변 추천
answer_voter = db.Table(
    "answer_voter",
    db.Column(
        "user_id",
        db.Integer,
        db.ForeignKey("user.id", ondelete="CASCADE"),
        primary_key=True,
    ),
    db.Column(
        "answer_id",
        db.Integer,
        db.ForeignKey("answer.id", ondelete="CASCADE"),
        primary_key=True,
    ),
)


class Question(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    subject = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text(), nullable=False)
    create_date = db.Column(db.DateTime(), nullable=False)
    user_id = db.Column(
        # CASCADE 부모가 지워진다면 자식도 같이 지움
        db.Integer,
        db.ForeignKey("user.id", ondelete="CASCADE"),
        nullable=False,
    )
    # User와 양방향 설정
    user = db.relationship("User", backref=db.backref("question_set"))
    # 접근하는 통로만 만들고(새로운테이블) 실제 Question테이블에 컬럼으로 생기진않음
    voter = db.relationship(
        "User", secondary=question_voter, backref=db.backref("question_voter_set")
    )
    modify_date = db.Column(db.DateTime(), nullable=True)


class Answer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    question_id = db.Column(
        db.Integer, db.ForeignKey("question.id", ondelete="CASCADE")
    )
    # Question과 양방향 설정
    question = db.relationship("Question", backref=db.backref("answer_set"))
    content = db.Column(db.Text(), nullable=False)
    create_date = db.Column(db.DateTime(), nullable=False)
    user_id = db.Column(
        db.Integer, db.ForeignKey("user.id", ondelete="CASCADE"), nullable=False
    )
    user = db.relationship("User", backref=db.backref("answer_set"))
    # 접근하는 통로만 만들고(새로운테이블) 실제 Answer테이블에 컬럼으로 생기진않음
    voter = db.relationship(
        "User", secondary=answer_voter, backref=db.backref("answer_voter_set")
    )
    modify_date = db.Column(db.DateTime(), nullable=True)


# 사용자
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False)  # text
    password = db.Column(db.String(100), nullable=False)  # text
    email = db.Column(db.String(100), nullable=False, unique=True)  # text
