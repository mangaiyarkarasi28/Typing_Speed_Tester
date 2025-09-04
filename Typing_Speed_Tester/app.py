from flask import Flask, render_template
import random

app = Flask(__name__)

# Sentences for typing practice
sentences = [
    "Python is a powerful programming language.",
    "Practice makes perfect in coding.",
    "Artificial Intelligence is changing the world.",
    "Typing speed improves with regular practice.",
    "Consistency is the key to success.",
    "The Typing Speed Tester is a Python-based application designed to help users measure their typing speed and accuracy. The project provides users with random sentences or passages to type within a given time frame. After typing, the system calculates the Words Per Minute (WPM), time taken, and accuracy percentage. It is a useful tool for students, professionals, and anyone who wants to improve their typing skills.",
    "The Typing Speed Tester is a Python-based project that allows users to practice typing and measure their performance. The application displays random sentences or passages for the user to type and records the time taken to complete the input. Based on the typed text, it calculates words per minute (WPM) and accuracy percentage, giving users valuable feedback about their typing speed and correctness. The project can be implemented as a console program or a web-based application using Flask, HTML, CSS, and JavaScript, making it both simple to use and visually interactive. This tool is helpful for students, professionals, and anyone looking to improve their typing skills through regular practice."
    
]

@app.route("/")
def home():
    sentence = random.choice(sentences)
    return render_template("index.html", sentence=sentence)

if __name__ == "__main__":
    app.run(debug=True)
