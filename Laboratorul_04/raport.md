## Laboratorul 4. Pe rețea: descoperă, ascultă, interceptează
* **Scaner concurent vs. secvențial:** Scanarea secvențială pe 1024 porturi durează ~100–1020 s (limitată de timeout-ul pe fiecare port filtrat), în timp ce execuția concurentă cu `ThreadPoolExecutor(max_workers=200)` reduce durata la câteva secunde. Porturi identificate pe ținta de test: `22` (`ssh`), `80` (`http`).
* **Analiză PCAP (`asculta.py`):** S-au filtrat pachetele HTTP (`doar_http.pcap`), s-au numărat porturile de destinație cu `Counter` și s-a extras antetul `Cookie` transmis în clar.
* **Apărare:** Utilizarea exclusivă a protocoalelor criptate (HTTPS/TLS), setarea flag-urilor `Secure` și `HttpOnly` pe cookie-uri și invalidarea reală a sesiunii pe server la deconectare.
