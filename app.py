from flask import Flask, render_template, request, redirect, url_for
import os
import subprocess
import re

app = Flask(__name__)

MICROSD = "/media/javii/36B4-EE72"
LOCAL = os.path.expanduser("~/Música")

RECOMMENDATIONS = [
    "Sabrina Carpenter - Espresso",
    "The Weeknd - Blinding Lights",
    "Dua Lipa - Houdini",
    "Feid - Classy 101",
    "Bad Bunny - Monaco"
]

def get_destination():
    if os.path.isdir(MICROSD):
        return MICROSD
    else:
        os.makedirs(LOCAL, exist_ok=True)
        return LOCAL

def download_song(user_input):
    dest = get_destination()

    if re.match(r'^https?://', user_input):
        query = user_input
    else:
        query = f"ytsearch1:{user_input}"

    command = [
        "yt-dlp",
        "-f", "bestaudio",
        "--extract-audio",
        "--audio-format", "mp3",
        "--yes-playlist",
        "-o", f"{dest}/%(title)s.%(ext)s",
        query
    ]

    subprocess.run(command)

@app.route("/", methods=["GET", "POST"])
def index():
    message = ""
    if request.method == "POST":
        user_input = request.form.get("query", "").strip()
        if user_input:
            download_song(user_input)
            message = "Descarga iniciada."

    return render_template("index.html", message=message, recs=RECOMMENDATIONS)

@app.route("/download/<song>")
def download_recommendation(song):
    download_song(song)
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
