from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.route('/hi')
def hi():
    return "Made By HuyDaiXu"

@app.route('/sendotp')
def send_otp():
    sdt = request.args.get('sdt')
    if not sdt:
        return jsonify({"error": "Missing sdt parameter"}), 400

    url = "https://m.tv360.vn/public/v1/auth/get-otp-login"
    headers = {
        "Host": "m.tv360.vn",                              # <-- Thêm host
        "User-Agent": "Mozilla/5.0 (Linux; Android 11; SM-A105G Build/RP1A.200720.012) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.7778.178 Mobile Safari/537.36",
        "Accept": "application/json, text/plain, */*",
        "Sec-Ch-Ua": '"Chromium";v="148", "Android WebView";v="148", "Not/A)Brand";v="99"'
    }
    payload = {"msisdn": sdt}

    try:
        resp = requests.post(url, json=payload, headers=headers)
        return jsonify(resp.json()), resp.status_code
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)