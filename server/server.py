from flask import Flask, request, jsonify
import util
import os

# Serve the frontend static files from the client/ directory (single-origin setup)
client_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'client'))
app = Flask(__name__, static_folder=client_dir, static_url_path='')


@app.route('/api/get_location_names', methods=['GET'])
def get_location_names():
    # return list of locations
    return jsonify({'locations': util.get_location_names()})


@app.route('/api/predict_home_price', methods=['GET', 'POST'])
def predict_home_price():
    # Accept JSON body (preferred) or form data / query params
    try:
        if request.is_json:
            data = request.get_json()
            total_sqft = float(data.get('total_sqft', 0))
            location = data.get('location', '')
            bhk = int(data.get('bhk', 0))
            bath = int(data.get('bath', 0))
        else:
            # fallback to form data or query params
            total_sqft = float(request.form.get('total_sqft') or request.args.get('total_sqft') or 0)
            location = request.form.get('location') or request.args.get('location') or ''
            bhk = int(request.form.get('bhk') or request.args.get('bhk') or 0)
            bath = int(request.form.get('bath') or request.args.get('bath') or 0)
    except Exception as e:
        return jsonify({'error': 'Invalid input', 'message': str(e)}), 400

    estimated_price = util.get_estimated_price(location, total_sqft, bhk, bath)
    return jsonify({'estimated_price': estimated_price})


@app.route('/')
def index():
    # Serve the client HTML as the index page
    return app.send_static_file('app.html')


if __name__ == "__main__":
    print("Starting Python Flask Server For Home Price Prediction...")
    util.load_saved_artifacts()
    # Bind to 0.0.0.0 for accessibility from other hosts if needed
    app.run(host='0.0.0.0', port=5000)