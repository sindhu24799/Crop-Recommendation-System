from flask import Flask, request, jsonify
from flask_cors import CORS

from services.ml_service import recommend_crop
from services.db_service import init_db, save_recommendation
from dotenv import load_dotenv
from routes.auth import bp as auth_bp
load_dotenv()

app = Flask(__name__)
CORS(app)


init_db()
app.register_blueprint(auth_bp)

@app.route('/api/recommend', methods=['POST'])
def recommend():
    data = request.get_json()
    try:
        crop = recommend_crop(data)
        save_recommendation(data, crop)
        return jsonify({'crop': crop})
    except Exception as e:
        return jsonify({'message': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)