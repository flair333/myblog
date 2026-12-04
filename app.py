
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>My First Cloud Application</title>
    </head>
    <body style="font-family: Arial;
                 text-align: center;
                 margin-top: 100px;">

        <h1>Welcome to Azure App Service!</h1>

        <h2>Flask Application</h2>

        <p>Deployed automatically using GitHub Actions.</p>

        <h3>Data science wali cloud computing k labs khoshi say complete kar rahi hay  </h3>

    </body>
    </html>
    """

@app.route("/about")
def about():
    return "This application is developed using Python Flask."

if __name__ == "__main__":
    app.run(debug=True)
