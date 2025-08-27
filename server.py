from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def main():
    return render_template("index.html")

@app.route("/greet", methods=["POST"])
def greet():
    name = request.form.get("name")
    if not name:
        name = "Anonim"
    return f"""
            <h2 style='
                text-align: center;
                color: #4f8cff;
                font-family: "Segoe UI", sans-serif;
                margin-top: 50px;
                text-shadow: 1px 1px 5px rgba(79, 140, 255, 0.3);
                font-weight: 600;
            '>Halo, {name}! Selamat Datang di Flask First App</h2>
            """

if __name__ == "__main__":
    app.run(debug=True)