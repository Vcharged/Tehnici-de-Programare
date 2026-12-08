## Laboratorul 6. Informații invizibile: forensics și steganografie
* **Decoder universal (`decode.py`):** Decodarea iterativă a straturilor (`base64 -> hex -> url`), spargerea cifrului XOR pe 1 octet prin forță brută (256 chei) și identificarea parolei din wordlist prin compararea hash-urilor.
* **Forensics & Steganografie (`forensics.py`):** Verificarea semnăturii binare (magic bytes), extragerea metadatelor EXIF și conversia coordonatelor GPS în grade zecimale, extragerea arhivei ZIP lipite la finalul `ascuns.png` (`PK\x03\x04`) și ascunderea/dezvăluirea mesajului prin steganografie LSB.
