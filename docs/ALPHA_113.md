# Alpha 113 — Brouillons français, lot 3/10

Ce lot renseigne 240 entrées supplémentaires. Le manifeste contient 3483 entrées en français : les 2 763 entrées de l’Alpha 110 conservées exactement et 720 entrées issues de la nouvelle passe provisoire. Les identifiants, nombres et libellés déjà identiques après encodage peuvent ne produire aucun changement binaire.

**Statut : brouillons à relire.** La traduction locale automatisée a reçu des corrections ponctuelles de vocabulaire, ponctuation, noms d’attaques et sens. Elle n’a pas reçu de révision linguistique exhaustive. Ce build ne constitue pas une traduction professionnelle finalisée ni une validation de jouabilité complète.

## Périmètre du lot

- `data/text/txt_item.dtx` : 61 entrées.
- `data/text/txt_menu.dtx` : 27 entrées.
- `data/text/txt_quest.dtx` : 121 entrées.
- `debug/txt_debug.dtx` : 31 entrées.

## Vérification technique

Conservation exacte du manifeste précédent, comparaison des textes encodés et des champs non modifiés avec les ROMs, sections ARM9/ARM7/overlays/FNT conservées, 1 245 références de scripts, reconstruction déterministe et patch réappliqué identique. Les contrôles hors sauts de ligne sont conservés dans le même ordre.

Les lignes dont la largeur est calculable sont plafonnées à 195 pixels. Les expansions dynamiques inconnues ne permettent pas cette garantie. Les limites de hauteur des nouveaux textes ne sont pas établies : aucune limite de lignes n’est revendiquée pour eux. Le rapport `reports/relecture-alpha-113.json` liste les textes à revoir, leurs lignes et les largeurs connues. Plusieurs textes excèdent quatre lignes ; certains champs contiennent plusieurs pages séparées par FF20. Les anciennes limites de quatre ou six lignes restent appliquées aux entrées précédentes.

Aucun essai en émulateur effectué. Contrôler les fenêtres, les pages, les noms longs, les accents et les transitions avant diffusion comme version jouable.

- Base JP CYJJ révision 00, CRC32 `1306A2ED`.
- Résultat CRC32 `482F4D5C`, SHA-256 `4a8038e63e980c59417326106115a4341ffcf7703ff79e014cd768272a63d90f`.
- Patch : 108097 octets, SHA-256 `83b3a97c8130bd241e3876a439e32aa117188c67f414a1e9f91b5d1a780154c3`.
- Manifeste : [alpha-113.json](../translations/alpha-113.json).
- Rapport de build : [build-alpha-113.json](../reports/build-alpha-113.json).
