from flask import Flask, request, jsonify
import util
app = Flask(__name__)
@app.route("/")
def get_location_names():
    response = jsonify[{
        'locations' : util.get_location_names()
    }]
    response.headers.add
if __name__ == "__main__":
    print("Running flask server")
    app.run()