import re
import requests
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

def extract_ips(log_content):
    """استخراج جميع عناوين IPv4 من نص اللوق"""
    ip_pattern = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'
    return re.findall(ip_pattern, log_content)

def fetch_ip_info(ip):
    """سحب بيانات IP ومزود الخدمة عبر API خارجي"""
    try:
        response = requests.get(f"http://ip-api.com/json/{ip}", timeout=3)
        if response.status_code == 200:
            data = response.json()
            if data.get("status") == "success":
                return {
                    "ip": ip,
                    "country": data.get("country", "Unknown"),
                    "isp": data.get("isp", "Unknown"),
                    "org": data.get("org", "Unknown")
                }
    except Exception:
        pass
    return {"ip": ip, "country": "Unknown", "isp": "Unknown", "org": "Unknown"}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    if 'file' not in request.files:
        return jsonify({"error": "لم يتم رفع أي ملف"}), 400
    
    file = request.files['file']
    content = file.read().decode('utf-8', errors='ignore')
    
    raw_ips = extract_ips(content)
    if not raw_ips:
        return jsonify({"error": "لم يتم العثور على عناوين IP داخل الملف"}), 404

    # تجميع وتكرار العناوين
    ip_counts = {}
    for ip in raw_ips:
        ip_counts[ip] = ip_counts.get(ip, 0) + 1

    # إثراء البيانات بـ ISP والموقع
    detailed_data = []
    isp_summary = {}

    for ip, count in ip_counts.items():
        info = fetch_ip_info(ip)
        info['count'] = count
        detailed_data.append(info)

        isp = info['isp']
        isp_summary[isp] = isp_summary.get(isp, 0) + count

    return jsonify({
        "total_requests": len(raw_ips),
        "unique_ips": len(ip_counts),
        "details": detailed_data,
        "isp_summary": isp_summary
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)