from flask import Flask, render_template, request, redirect, url_for
import boto3

app = Flask(__name__)

REGION = "ap-south-1"
TABLE_NAME = "gitea-lab5-crud"

dynamodb = boto3.resource("dynamodb", region_name=REGION)
table = dynamodb.Table(TABLE_NAME)


@app.route("/")
def index():
    response = table.scan()
    items = response.get("Items", [])
    return render_template("index.html", items=items)


@app.route("/create", methods=["POST"])
def create():
    item = {
        "id": request.form["id"],
        "name": request.form["name"],
        "age": int(request.form["age"]),
        "active": request.form.get("active") == "true",
        "skills": [
            x.strip()
            for x in request.form["skills"].split(",")
            if x.strip()
        ],
        "details": {
            "branch": request.form["branch"],
            "semester": int(request.form["semester"])
        }
    }

    table.put_item(Item=item)

    return redirect(url_for("index"))


@app.route("/update", methods=["POST"])
def update():
    item_id = request.form["id"]

    table.update_item(
        Key={"id": item_id},
        UpdateExpression="""
            SET #n = :name,
                age = :age,
                active = :active,
                skills = :skills,
                details = :details
        """,
        ExpressionAttributeNames={
            "#n": "name"
        },
        ExpressionAttributeValues={
            ":name": request.form["name"],
            ":age": int(request.form["age"]),
            ":active": request.form.get("active") == "true",
            ":skills": [
                x.strip()
                for x in request.form["skills"].split(",")
                if x.strip()
            ],
            ":details": {
                "branch": request.form["branch"],
                "semester": int(request.form["semester"])
            }
        }
    )

    return redirect(url_for("index"))


@app.route("/delete/<item_id>", methods=["POST"])
def delete(item_id):
    table.delete_item(
        Key={"id": item_id}
    )

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
