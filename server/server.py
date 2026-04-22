from flask import Flask, request, jsonify, send_file
import util
app = Flask(__name__)

util.load_saved_artifacts()

@app.route('/')
def index():
    return send_file('../client/app.html')

@app.route('/app.js')
def app_js():
    return send_file('../client/app.js')

@app.route('/app.css')
def app_css():
    return send_file('../client/app.css')

@app.route('/get_location_names')
def get_location_names():
    response = jsonify({
        'locations':util.get_location_names()
    })
    response.headers.add('Access-Control-Allow-Origin', '*')
    return response

@app.route('/predict_home_price',methods=['POST'])
def predict_home_price():
    total_sqft = float(request.form['total_sqft'])
    location = request.form['location']
    bhk = int(request.form['bhk'])
    bath = int(request.form['bath'])

    response = jsonify({
        'estimated_price': util.get_estimated_price(location,bhk,bath,total_sqft)
    })
    return response



if __name__ == '__main__':
    print("Starting Python Flask Server For Bangalore Home Price Prediction....")
    app.run()