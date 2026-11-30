from flask import Flask

# Create the Glow Guide website
app = Flask(__name__)

# Homepage
@app.route("/")
def home():
    return """
    <h1>Welcome to Glow Guide!</h1>
    <p>Your personalized skincare routine tracker.</p>
    <p>Let's start your glow journey!</p>
    """

# Run the website
if __name__ == "__main__":
    app.run(debug=True)