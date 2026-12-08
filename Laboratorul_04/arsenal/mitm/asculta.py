from collections import Counter
import re
from scapy.all import rdpcap, wrpcap, TCP, Raw


def main():
    # B1. Incarci captura si te uiti la ea
    pachete = rdpcap("captura.pcap")
    print("pachete:", len(pachete))
    for pkt in pachete[:5]:
        print(pkt.summary())

    # B2. Filtrezi HTTP si scoti cookie-ul
    for pkt in pachete:
        if pkt.haslayer(TCP) and pkt.haslayer(Raw):
            date = pkt[Raw].load.decode(errors="ignore")
            if "HTTP" in date or "GET" in date:
                for linie in date.split("\r\n"):
                    if "Cookie:" in linie:
                        print("Cookie gasit:", linie)

    # B3. Profilul traficului cu Counter
    c = Counter()
    for pkt in pachete:
        if pkt.haslayer(TCP):
            c[pkt[TCP].dport] += 1
    print("Top porturi:", c.most_common(3))

    # B4. Extragere cu regex: emailuri si IP-uri
    for pkt in pachete:
        if pkt.haslayer(Raw):
            text = pkt[Raw].load.decode(errors="ignore")
            emailuri = re.findall(r"[a-zA-Z0-9_]+@[a-zA-Z0-9._]+", text)
            ip_uri = re.findall(r"[0-9]+[.][0-9]+[.][0-9]+[.][0-9]+", text)
            if emailuri:
                print("Emailuri:", emailuri)
            if ip_uri:
                print("IP-uri:", ip_uri)

    # B5. Salvezi captura filtrata cu wrpcap
    http = [p for p in pachete if p.haslayer(Raw) and b"HTTP" in p[Raw].load]
    wrpcap("doar_http.pcap", http)
    print("salvat", len(http), "pachete in doar_http.pcap")


if __name__ == "__main__":
    main()
