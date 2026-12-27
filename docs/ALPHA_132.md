# Alpha 132 — Alignement de tous les Combat Logs (133/133)

## Contexte

Sur la capture MelonDS de l’écran `- COMBAT LOG -`, `Cœur détruit : main droite !` (`184 px`) s’affiche proprement sur 1 ligne avec marge avant la barre de défilement. L’audit complet de `data/text/txt_log.dtx` (`133` entrées) a montré **37 lignes > 180 px** et **22 entrées sur 2 lignes** (dont de nombreux `!` orphelins).

## Correctif

36 entrées de `data/text/txt_log.dtx` ont été resserrées (journal complet dans [corrections-alpha-132.json](../reports/corrections-alpha-132.json)) :
- **133/133** entrées tiennent désormais sur **1 seule ligne ≤ 184 px**.
- **0** retour à la ligne et **0** `!` orphelin.
- Les correctifs d’Alpha 129 (contour noir des accents), Alpha 130 (résidus anglais et balises de nom) et Alpha 131 (écran MISSION CLEAR!) sont conservés intacts.

## Empreintes

- ROM Alpha 132 : CRC32 `CC699D4F`, SHA-256 `46ece27e8f54c67052737a96b880c412ecf6a00f172920663c3e92781a7ecf8e`.
- Patch `patches/bahamut-fr-alpha-132.xdelta` : `203 131` octets, SHA-256 `55fc85965cae6acc267156e063248a7bd5ff7d1e6c90edfb730066b4918fcdc3`.
- Réapplication `xdelta3 -d` sur `jp.nds` : identique octet pour octet.
