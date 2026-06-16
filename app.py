from datetime import datetime
from flask import Flask, render_template, request
import re

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    result = ""
    score = 0
    url = ""
    reasons = []
    scan_time = ""

    if request.method == "POST":

        scan_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        url = request.form["url"]

        if "login" in url.lower():
            score += 1
            reasons.append("Contains 'login'")

        if "verify" in url.lower():
            score += 1
            reasons.append("Contains 'verify'")

        if "secure" in url.lower():
            score += 1
            reasons.append("Contains 'secure'")

        if "bank" in url.lower():
            score += 1
            reasons.append("Contains 'bank'")

        if "@" in url:
            score += 3
            reasons.append("Contains '@' symbol")

        if not url.startswith("https://"):
            score += 2
            reasons.append("Does not use HTTPS")

        ip_pattern = r"(\d{1,3}\.){3}\d{1,3}"

        if re.search(ip_pattern, url):
            score += 3
            reasons.append("Uses IP address")

        if len(url) > 50:
            score += 2
            reasons.append("URL is unusually long")

        if url.count(".") > 3:
            score += 2
            reasons.append("Contains many subdomains")

        if score >= 6:
            result = "PHISHING WEBSITE"

        elif score >= 3:
            result = "SUSPICIOUS WEBSITE"

        else:
            result = "SAFE WEBSITE"

    return render_template(
        "index.html",
        result=result,
        score=score,
        url=url,
        reasons=reasons,
        scan_time=scan_time
    )

if __name__ == "__main__":
    app.run