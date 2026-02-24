from flask import Flask, render_template
import random
from scrapper import get_quotes

app = Flask(__name__)

@app.route("/")
def home():
    quotes = get_quotes()
    quote_obj = random.choice(quotes)   # random quote object
    quote_text = quote_obj["text"]
    author = quote_obj["author"]

    return render_template("index.html", quote=quote_text, author=author)

if __name__ == "__main__":
    app.run(debug=True)