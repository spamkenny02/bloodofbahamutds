# Alpha 111 — Brouillons français, lot 1/10

Ce lot renseigne 240 entrées supplémentaires. Le manifeste contient 3003 entrées en français : les 2 763 entrées de l’Alpha 110 conservées exactement et 240 entrées issues de la nouvelle passe provisoire. Les identifiants, nombres et libellés déjà identiques après encodage peuvent ne produire aucun changement binaire.

**Statut : brouillons à relire.** La traduction locale automatisée a reçu des corrections ponctuelles de vocabulaire, ponctuation, noms d’attaques et sens. Elle n’a pas reçu de révision linguistique exhaustive. Ce build ne constitue pas une traduction professionnelle finalisée ni une validation de jouabilité complète.

## Périmètre du lot

- `data/text/txt_beast.dtx` : 131 entrées.
- `data/text/txt_chara.dtx` : 1 entrées.
- `data/text/txt_general.dtx` : 1 entrées.
- `data/text/txt_honor.dtx` : 107 entrées.

## Vérification technique

Conservation exacte du manifeste précédent, comparaison des textes encodés et des champs non modifiés avec les ROMs, sections ARM9/ARM7/overlays/FNT conservées, 1 245 références de scripts, reconstruction déterministe et patch réappliqué identique. Les contrôles hors sauts de ligne sont conservés dans le même ordre.

Les lignes dont la largeur est calculable sont plafonnées à 195 pixels. Les expansions dynamiques inconnues ne permettent pas cette garantie. Les limites de hauteur des nouveaux textes ne sont pas établies : aucune limite de lignes n’est revendiquée pour eux. Le rapport `reports/relecture-alpha-111.json` liste les textes à revoir, leurs lignes et les largeurs connues. Plusieurs textes excèdent quatre lignes ; certains champs contiennent plusieurs pages séparées par FF20. Les anciennes limites de quatre ou six lignes restent appliquées aux entrées précédentes.

Aucun essai en émulateur effectué. Contrôler les fenêtres, les pages, les noms longs, les accents et les transitions avant diffusion comme version jouable.

- Base JP CYJJ révision 00, CRC32 `1306A2ED`.
- Résultat CRC32 `48A68806`, SHA-256 `b953cef7ae172a42cb0243f7f718daea2e283fa2ec39ef46c17ada598619331e`.
- Patch : 77662 octets, SHA-256 `7eeff371c6ab879a8b18efbf9ae1a8d3b40b6d1f2874c42464a8d5c41ac30fc3`.
- Manifeste : [alpha-111.json](../translations/alpha-111.json).
- Rapport de build : [build-alpha-111.json](../reports/build-alpha-111.json).
