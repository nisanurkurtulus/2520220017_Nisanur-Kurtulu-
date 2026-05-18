from datetime import datetime


def generate_html_report(target_ip, nmap_results, header_results, ai_analysis):
    report_name = "security_report.html"

    html_content = f"""
<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <title>AI Destekli Ağ Güvenlik Raporu</title>

    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 40px;
            background-color: #f4f4f4;
        }}

        .container {{
            background-color: white;
            padding: 25px;
            border-radius: 10px;
        }}

        h1 {{
            color: #1f2937;
        }}

        h2 {{
            color: #374151;
            border-bottom: 2px solid #ddd;
            padding-bottom: 5px;
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 25px;
        }}

        th, td {{
            border: 1px solid #ccc;
            padding: 10px;
            text-align: left;
        }}

        th {{
            background-color: #1f2937;
            color: white;
        }}

        pre {{
            background-color: #eeeeee;
            padding: 15px;
            white-space: pre-wrap;
            border-radius: 5px;
            overflow-x: auto;
        }}

        .info {{
            background-color: #eef2ff;
            padding: 12px;
            border-left: 5px solid #4f46e5;
            margin-bottom: 20px;
        }}
    </style>
</head>

<body>
<div class="container">

    <h1>AI Destekli Ağ Güvenlik Tarama Raporu</h1>

    <div class="info">
        <p><strong>Hedef IP:</strong> {target_ip}</p>
        <p><strong>Rapor Tarihi:</strong> {datetime.now().strftime("%d.%m.%Y %H:%M")}</p>
        <p><strong>Kullanılan Modüller:</strong> M1 Port Tarama + M3 Web Header Analizi</p>
    </div>

    <h2>1. Nmap Port Tarama Sonuçları</h2>

    <table>
        <tr>
            <th>Port</th>
            <th>Protokol</th>
            <th>Durum</th>
            <th>Servis</th>
            <th>Ürün</th>
            <th>Versiyon</th>
        </tr>
"""

    for item in nmap_results:
        html_content += f"""
        <tr>
            <td>{item['port']}</td>
            <td>{item['protocol']}</td>
            <td>{item['state']}</td>
            <td>{item['service']}</td>
            <td>{item['product']}</td>
            <td>{item['version']}</td>
        </tr>
"""

    html_content += f"""
    </table>

    <h2>2. Web Header Analizi Sonuçları</h2>
    <pre>{header_results}</pre>

    <h2>3. AI Risk Analizi ve Öneriler</h2>
    <pre>{ai_analysis}</pre>

</div>
</body>
</html>
"""

    with open(report_name, "w", encoding="utf-8") as file:
        file.write(html_content)

    return report_name
