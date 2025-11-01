from flask import Flask
from flask_cors import CORS
from database import Base, engine
from routes.auth_routes import auth_routes

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})  

Base.metadata.create_all(bind=engine)

app.register_blueprint(auth_routes, url_prefix="/api/auth")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
