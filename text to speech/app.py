from flask import Flask, request, render_template, send_file
from gtts import gTTS
import time

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/speak", methods=["POST"])
def speak():
    text = request.form["text"]
    filename = f"speech_{int(time.time())}.mp3"
    tts = gTTS(text=text, lang="en")
    tts.save(filename)
    return send_file(filename, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
