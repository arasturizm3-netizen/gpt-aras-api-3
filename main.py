from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

API_URL = "https://api-coreprod-cluster6.obus.com.tr/api/Reporting/SalesAndRefundSummary"
AUTH_HEADER = {"Authorization": "Basic MTIzNDU2MHg2NTUwR21STG5QYXJ5bnVt"}
DEFAULT_PARAMS = {"partnerId": 2006, "branchId": 37, "userId": 330}

@app.route("/", methods=["GET"])
def health_check():
    return "GPT-Aras Proxy is running.", 200

@app.route("/getSalesAndRefunds", methods=["POST"])
def get_sales_and_refunds():
    data = request.json
    start = data.get("startDate")
    end = data.get("endDate")

    if not start or not end:
        return jsonify({"error": "startDate and endDate required"}), 400

    params = {**DEFAULT_PARAMS, "startDate": start, "endDate": end}

    try:
        response = requests.get(API_URL, headers=AUTH_HEADER, params=params)
        response.raise_for_status()
        return jsonify(response.json())
    except requests.exceptions.RequestException as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)