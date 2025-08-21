# entity와 같은 개념

from book import db
from sqlalchemy import text


class Book(db.Model):
    code = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)  # text
    author = db.Column(db.String(50), nullable=False)  # text
    price = db.Column(db.Integer, nullable=False)  # text
    description = db.Column(db.Text())  # textarea
    created = db.Column(db.DateTime(), nullable=False)
    # default=False (flask app 실행)
    # default=False, server_default=text("false") <= 이렇게 해줘야 테이블 생성 구문에 반영됨


# 사용자
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False)  # text
    password = db.Column(db.String(100), nullable=False)  # text
    email = db.Column(db.String(100), nullable=False, unique=True)  # text
