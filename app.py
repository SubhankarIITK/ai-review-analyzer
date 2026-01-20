from flask import Flask, render_template, request
from analyzer import analyze_review

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None

    if request.method == "POST":
        review_text = request.form.get("review")

        try:
            result = analyze_review(review_text)
        except Exception as e:
            error = f"Backend error: {str(e)}"

    return render_template("index.html", result=result, error=error)

if __name__ == "__main__":
    app.run(debug=True)
