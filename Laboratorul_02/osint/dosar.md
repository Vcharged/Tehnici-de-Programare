# Dosar OSINT: [Subiect / Self-OSINT]

## Fapte (două sau mai multe surse confirmate)
* **Conturi publice corelate prin același username și bio:** Profilul GitHub (`https://github.com/<user>`) și profilul GitLab (`https://gitlab.com/<user>`) folosesc același nume complet, aceeași fotografie de profil și link către același portofoliu personal (Sursa 1: GitHub API/profil public; Sursa 2: GitLab profil public).
* **Infrastructură asociată domeniului de test (`example.com`):** Serverele de nume autoritative sunt `a.iana-servers.net` și `b.iana-servers.net`, confirmate atât prin interogarea registrului WHOIS, cât și prin înregistrările NS din DNS (Sursa 1: WHOIS IANA; Sursa 2: DNS resolver NS).

## Ipoteze (o singură sursă / necesită verificare suplimentară)
* **Posibil cont asociat pe Reddit (`https://www.reddit.com/user/<user>`):** Interogarea HTTP a returnat codul `200`, însă platforma poate returna cod `200` și pentru pagini de profil ne revendicate sau fără avatar/bio corelat (Sursa: `utilizator.py` HTTP status 200).
* **Subdomeniu istoric sau de test (`dev.example.com`):** Apare în jurnalele publice Certificate Transparency, dar nu are o înregistrare DNS `A` activă în prezent (Sursa: `crt.sh` JSON log).

## Ce am învățat despre propria amprentă digitală
1. **Reutilizarea numelui de utilizator (username reuse):** Folosirea aceluiași pseudonim pe mai multe platforme permite corelarea rapidă a activității publice printr-un simplu script de enumerare HTTP.
2. **Metadatele din commit-uri și fișiere:** Adresa de e-mail configurată în Git (`git config user.email`) și metadatele EXIF/PDF ale documentelor încărcate public pot expune informații personale dacă nu sunt curățate înainte de publicare.
3. **Măsuri de remediere aplicate:** Activarea opțiunii de protecție a adresei de e-mail pe GitHub (`noreply`), eliminarea metadatelor EXIF din imaginile publicate și separarea pseudonimelor între conturile profesionale și cele personale.
