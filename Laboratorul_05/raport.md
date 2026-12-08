## Laboratorul 5. Aplicația web: recon, conținut și exploatare
* **Recon (`recon.py`):** Ținta rulează `Apache/2.2.8 (Ubuntu) DAV/2` (`PHP/5.2.4`). În `robots.txt` apare `Disallow: /`, iar prin wordlist s-au identificat directoarele accesibile (`test`, `phpmyadmin`) și protejate (`config` — 403).
* **SQL Injection & LFI (`sqli.py`):** Payload-ul `1' OR '1'='1` returnează un răspuns semnificativ mai lung decât cererea normală (`id=1`), confirmând SQLi; `../../../../etc/passwd` confirmă citirea fișierelor locale (`root:`).
* **Apărare:** Utilizarea interogărilor parametrizate (`SELECT * FROM u WHERE nume = ?`), validarea strictă a căilor prin allowlist și verificarea permisiunilor pe server.
