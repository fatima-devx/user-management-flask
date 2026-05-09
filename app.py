from flask import Flask, render_template, request
import json
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(BASE_DIR, "data.json")


@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]

        new_user = {
            "name": name,
            "email": email
        }

        # قراءة البيانات القديمة
        try:
            with open(file_path, "r") as file:
                data = json.load(file)
        except:
            data = []

        # إضافة المستخدم الجديد
        data.append(new_user)

        # حفظ البيانات
        with open(file_path, "w") as file:
            json.dump(data, file, indent=4)

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)