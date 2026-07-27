from flask import Blueprint, request, jsonify

from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash

from database import db
from models import User

auth = Blueprint("auth", __name__)

@auth.route("/register", methods=["POST"])
def register():

    data = request.json

    if User.query.filter_by(email=data["email"]).first():

        return jsonify({"message":"Email already exists"}),400

    user = User(

        name=data["name"],

        email=data["email"],

        password=generate_password_hash(data["password"])

    )

    db.session.add(user)

    db.session.commit()

    return jsonify({"message":"Registration Successful"})


@auth.route("/login", methods=["POST"])
def login():

    data = request.json

    user = User.query.filter_by(email=data["email"]).first()

    if user and check_password_hash(user.password,data["password"]):

        return jsonify({

            "success": True,

            "message":"Login Successful",

            "user":{
                "id": user.id,

                "name": user.name,

                "email": user.email
            }

        })

    return jsonify({"message":"Invalid Credentials"}),401