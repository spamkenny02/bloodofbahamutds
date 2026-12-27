# Alpha 114 — Brouillons français, lot 4/10

Ce lot renseigne 239 entrées supplémentaires. Le manifeste contient 3722 entrées en français : les 2 763 entrées de l’Alpha 110 conservées exactement et 959 entrées issues de la nouvelle passe provisoire. Les identifiants, nombres et libellés déjà identiques après encodage peuvent ne produire aucun changement binaire.

**Statut : brouillons à relire.** La traduction locale automatisée a reçu des corrections ponctuelles de vocabulaire, ponctuation, noms d’attaques et sens. Elle n’a pas reçu de révision linguistique exhaustive. Ce build ne constitue pas une traduction professionnelle finalisée ni une validation de jouabilité complète.

## Périmètre du lot

- `debug/txt_debug.dtx` : 8 entrées.
- `debug/txt_debug_h.dtx` : 192 entrées.
- `data/event/event_txt.dpk` : 39 entrées.

## Vérification technique

Conservation exacte du manifeste précédent, comparaison des textes encodés et des champs non modifiés avec les ROMs, sections ARM9/ARM7/overlays/FNT conservées, 1 245 références de scripts, reconstruction déterministe et patch réappliqué identique. Les contrôles hors sauts de ligne sont conservés dans le même ordre.

Les lignes dont la largeur est calculable sont plafonnées à 195 pixels. Les expansions dynamiques inconnues ne permettent pas cette garantie. Les limites de hauteur des nouveaux textes ne sont pas établies : aucune limite de lignes n’est revendiquée pour eux. Le rapport `reports/relecture-alpha-114.json` liste les textes à revoir, leurs lignes et les largeurs connues. Plusieurs textes excèdent quatre lignes ; certains champs contiennent plusieurs pages séparées par FF20. Les anciennes limites de quatre ou six lignes restent appliquées aux entrées précédentes.

Aucun essai en émulateur effectué. Contrôler les fenêtres, les pages, les noms longs, les accents et les transitions avant diffusion comme version jouable.

- Base JP CYJJ révision 00, CRC32 `1306A2ED`.
- Résultat CRC32 `1AA265C3`, SHA-256 `bccafed3e50aa1ae9554b196e69c7c27fd87e118e63f55790af689e10df2f761`.
- Patch : 111220 octets, SHA-256 `cdcbb89e689779dec9690b1d2b193f84e51d0bffcc5bacc8bbac4012db8def5d`.
- Manifeste : [alpha-114.json](../translations/alpha-114.json).
- Rapport de build : [build-alpha-114.json](../reports/build-alpha-114.json).
