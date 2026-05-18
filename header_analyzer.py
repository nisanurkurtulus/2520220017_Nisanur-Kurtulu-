import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


SECURITY_HEADERS = [
    "Content-Security-Policy",
    "X-Frame-Options",
    "X-Content-Type-Options",
    "Strict-Transport-Security",
    "Referrer-Policy",
    "Permissions-Policy"
]


def analyze_headers(target_ip, open_ports):
    findings = []
    web_ports = []

    for item in open_ports:
        if item["port"] in [80, 443, 8080, 8000, 8180]:
            web_ports.append(item["port"])

    if not web_ports:
        return [{
            "message": "Hedefte web servisi tespit edilmediği için header analizi yapılmadı."
        }]

    for port in web_ports:
        if port == 443:
            url = f"https://{target_ip}"
        elif port == 80:
            url = f"http://{target_ip}"
        else:
            url = f"http://{target_ip}:{port}"

        try:
            response = requests.get(url, timeout=5, verify=False)
            headers = response.headers

            missing_headers = []
            existing_headers = {}

            for security_header in SECURITY_HEADERS:
                if security_header in headers:
                    existing_headers[security_header] = headers[security_header]
                else:
                    missing_headers.append(security_header)

            findings.append({
                "url": url,
                "status_code": response.status_code,
                "existing_security_headers": existing_headers,
                "missing_security_headers": missing_headers
            })

        except requests.exceptions.RequestException as error:
            findings.append({
                "url": url,
                "error": str(error)
            })

    return findings
