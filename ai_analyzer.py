import os
from dotenv import load_dotenv
import google.generativeai as genai


load_dotenv()


def analyze_with_ai(nmap_results, header_results):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return "API anahtarı bulunamadı. Lütfen .env dosyasına GEMINI_API_KEY ekleyin."

    try:
        genai.configure(api_key=api_key)

        model = genai.GenerativeModel("gemini-2.5-flash")

        prompt = f"""
Sen bir siber güvenlik analistisin.

Aşağıdaki güvenlik tarama sonuçlarını Türkçe olarak değerlendir.

Görevlerin:
1. Açık portları ve servisleri risk açısından yorumla.
2. Web güvenlik header analizini açıkla.
3. Eksik güvenlik başlıklarının oluşturabileceği riskleri belirt.
4. Kapatılması veya güncellenmesi gereken servisler için öneri ver.
5. Genel güvenlik özeti yaz.
6. Yönetici seviyesinde anlaşılır kısa bir sonuç ekle.

Nmap Port Tarama Sonuçları:
{nmap_results}

Web Header Analizi Sonuçları:
{header_results}
"""

        response = model.generate_content(prompt)
        return response.text

    except Exception as error:
        return f"AI analizi sırasında hata oluştu: {error}"
