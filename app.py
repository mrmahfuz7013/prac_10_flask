"""
CP1404 Practical 10 - Flask Web Framework Demo
Routes included:
  /                 -> Hello World :)
  /greet            -> Simple greeting
  /greet/<name>     -> Personalised greeting
  /f/<celsius>      -> Convert Celsius to Fahrenheit (with SRP)
"""

from flask import Flask

app = Flask(__name__)


@app.route("/")
def hello_world():
    """Display a Hello World message."""
    return "<h1>Hello World :)</h1>"


@app.route("/greet")
@app.route("/greet/<name>")
def greet(name=""):
    """Greet the user, optionally using a name from the URL."""
    if name:
        return f"Hello {name}"
    return "Hello"


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert Celsius to Fahrenheit."""
    return celsius * 9.0 / 5 + 32


@app.route("/f/<celsius>")
def show_fahrenheit(celsius):
    """Convert Celsius from URL to Fahrenheit and display result."""
    try:
        celsius_value = float(celsius)
    except ValueError:
        return "Invalid Celsius value. Please enter a number."

    fahrenheit_value = celsius_to_fahrenheit(celsius_value)
    # Final (improved) version with useful text
    return f"{celsius_value} Celsius is {fahrenheit_value:.2f} Fahrenheit."


if __name__ == "__main__":
    app.run(debug=True)
