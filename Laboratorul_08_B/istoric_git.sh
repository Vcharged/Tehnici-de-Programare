#!/usr/bin/env bash
# Secventa exacta a celor 10 commit-uri de depanare in depozitul exercitiu-git:
git add depanare
git commit -m "Pornire: inventar.py stricat"
git commit -am "1. SyntaxError: adaugat ':' la def incarca(cale)"
git commit -am "2. IndentationError: indentat return None in port_valid"
git commit -am "3. NameError: corectat tinta -> tinte la len(tinte)"
git commit -am "4. TypeError: folosit f-string la Tinte citite"
git commit -am "5. KeyError: folosit t.get('serviciu', 'necunoscut')"
git commit -am "6. NoneType: adaugat return grupe in pe_servicii"
git commit -am "7. TypeError prag: adaugat type=int in argparse"
git commit -am "8. ValueError port invalid: folosit port_valid in peste_prag"
git commit -am "9. Eroare tacuta: setdefault la grupe in loc de suprascriere cu []"
git commit -am "10. Eroare tacuta: scos return rezultat in afara buclei din peste_prag"
git add depanare/raport_inventar.json
git commit -m "Raportul uneltei reparate"
git push
