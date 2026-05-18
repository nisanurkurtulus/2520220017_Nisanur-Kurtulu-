import nmap


def run_nmap_scan(target_ip):
    scanner = nmap.PortScanner()

    print(f"[+] {target_ip} için Nmap taraması başlatıldı...")

    try:
        scanner.scan(
            hosts=target_ip,
            arguments="-sV -T4"
        )
    except Exception as error:
        print(f"[-] Nmap taraması sırasında hata oluştu: {error}")
        return []

    results = []

    if target_ip not in scanner.all_hosts():
        print("[-] Hedef bulunamadı veya yanıt vermiyor.")
        return results

    for protocol in scanner[target_ip].all_protocols():
        ports = scanner[target_ip][protocol].keys()

        for port in ports:
            port_info = scanner[target_ip][protocol][port]

            result = {
                "port": port,
                "protocol": protocol,
                "state": port_info.get("state", "unknown"),
                "service": port_info.get("name", "unknown"),
                "product": port_info.get("product", "unknown"),
                "version": port_info.get("version", "unknown")
            }

            results.append(result)

    return results
