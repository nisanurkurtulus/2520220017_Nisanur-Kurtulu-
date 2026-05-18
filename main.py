from nmap_scanner import run_nmap_scan
from header_analyzer import analyze_headers
from ai_analyzer import analyze_with_ai
from report_generator import generate_html_report


def main():
    print("======================================")
    print("AI Destekli Ağ Güvenlik Tarayıcı Aracı")
    print("======================================")

    target_ip = input("Hedef IP adresini giriniz: ").strip()

    if not target_ip:
        print("[-] Hedef IP boş bırakılamaz.")
        return

    print("\n[1] M1 - Nmap port taraması çalışıyor...")
    nmap_results = run_nmap_scan(target_ip)

    if not nmap_results:
        print("[-] Açık port bulunamadı veya hedefe ulaşılamadı.")
        return

    print("\n[+] Nmap Sonuçları:")
    for item in nmap_results:
        print(
            f"Port: {item['port']} | "
            f"Protokol: {item['protocol']} | "
            f"Durum: {item['state']} | "
            f"Servis: {item['service']} | "
            f"Ürün: {item['product']} | "
            f"Versiyon: {item['version']}"
        )

    print("\n[2] M3 - Web header analizi çalışıyor...")
    header_results = analyze_headers(target_ip, nmap_results)

    print("\n[+] Header Analizi Sonuçları:")
    print(header_results)

    print("\n[3] AI analizi alınıyor...")
    ai_analysis = analyze_with_ai(nmap_results, header_results)

    print("\n[+] AI Analizi:")
    print(ai_analysis)

    print("\n[4] HTML rapor oluşturuluyor...")
    report_file = generate_html_report(
        target_ip,
        nmap_results,
        header_results,
        ai_analysis
    )

    print(f"\n[+] Rapor başarıyla oluşturuldu: {report_file}")
    print("[+] Raporu açmak için terminale şunu yazabilirsin:")
    print(f"xdg-open {report_file}")


if __name__ == "__main__":
    main()
