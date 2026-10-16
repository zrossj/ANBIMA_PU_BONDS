from flask import Flask, request, jsonify
import subprocess
import sys
import json



app = Flask(__name__)

@app.route("/", methods = ['GET'])

def welcome():

    home_page_msg = {'home': 'This is the TesouroDireto API.', 
                     "endpoints": {"/hook": "POST - send message:run to make a call for the execution of the script"}
                     }
    
    return jsonify(home_page_msg)


@app.route("/hook", methods = ['POST'])

def main():
    data = request.get_json(silent=True)

    if not data:
       return jsonify({"Error": "Invalid or missing JSON."}), 400

    if data.get('message') == 'run':
        result, status_code = run_pyscript()

        return jsonify(result), status_code
    
    return jsonify({"Error": "Please, follow the instructions in the home page for correct use."}), 400



def run_pyscript():

    try:
        result = subprocess.run([sys.executable, 'main.py'], capture_output=True, text=True)
        return {"stdout": result.stdout, 
                "stderr": result.stderr}, 200

    except Exception as e:
        
        return {"Error": str(e)}, 400



if __name__ == '__main__':
    app.run(host="0.0.0.0", port = 5000, debug = True)