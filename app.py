from flask import Flask, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Database setup
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///team.db'

db = SQLAlchemy(app)

# Database Table
class User(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100))

    available = db.Column(db.Boolean)

# Home Page
@app.route('/')
def home():

    users = User.query.all()

    html = """

    <h1>Team Availability Tracker</h1>

    """

    for user in users:

        # Conditional Rendering
        if user.available:

            status = "AVAILABLE"

            color = "green"

        else:

            status = "BUSY"

            color = "red"

        html += f"""

        <div style="
            border:1px solid gray;
            padding:15px;
            margin:10px;
            width:300px;
        ">

            <h3>{user.name}</h3>

            <p style="color:{color}">
                Status: {status}
            </p>

            <a href='/toggle/{user.id}'>
                <button>Toggle Status</button>
            </a>

        </div>

        """

    return html

# Toggle Status
@app.route('/toggle/<int:id>')
def toggle(id):

    user = User.query.get(id)

    # Boolean toggle
    user.available = not user.available

    db.session.commit()

    return redirect('/')

# Create Database
with app.app_context():

    db.create_all()

    if User.query.count() == 0:

        db.session.add(
            User(name="Alex Rivers", available=True)
        )

        db.session.add(
            User(name="Samantha Chen", available=False)
        )

        db.session.add(
            User(name="Jordan Taylor", available=True)
        )

        db.session.commit()

app.run(debug=True)