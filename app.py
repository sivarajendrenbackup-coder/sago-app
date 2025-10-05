from flask import Flask, render_template

# Initialize the Flask application
app = Flask(__name__)

# This route will serve your homepage/placeholder page
@app.route('/')
def home():
    """Renders the homepage."""
    return render_template('home.html')

# Add other routes for review pages here in the future