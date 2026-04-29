from flask import Flask
from config import Config
from extensions import db
from routes.student_routes import student_bp
from flask_jwt_extended import JWTManager
from routes.auth_routes import auth_bp

app = Flask(__name__)
app.config.from_object(Config)

#Initialize DB
db.init_app(app)

#JWT SETUP
jwt = JWTManager(app)

#Register Routes
app.register_blueprint(student_bp)
app.register_blueprint(auth_bp)

#create tables
with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)