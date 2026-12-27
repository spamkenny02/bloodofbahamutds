# Alpha 119 — Brouillons français, lot 9/10

Ce lot renseigne 240 entrées supplémentaires. Le manifeste contient 4921 entrées en français : les 2 763 entrées de l’Alpha 110 conservées exactement et 2158 entrées issues de la nouvelle passe provisoire. Les identifiants, nombres et libellés déjà identiques après encodage peuvent ne produire aucun changement binaire.

**Statut : brouillons à relire.** La traduction locale automatisée a reçu des corrections ponctuelles de vocabulaire, ponctuation, noms d’attaques et sens. Elle n’a pas reçu de révision linguistique exhaustive. Ce build ne constitue pas une traduction professionnelle finalisée ni une validation de jouabilité complète.

## Périmètre du lot

- `data/event/event_txt.dpk` : 240 entrées.

## Vérification technique

Conservation exacte du manifeste précédent, comparaison des textes encodés et des champs non modifiés avec les ROMs, sections ARM9/ARM7/overlays/FNT conservées, 1 245 références de scripts, reconstruction déterministe et patch réappliqué identique. Les contrôles hors sauts de ligne sont conservés dans le même ordre.

Les lignes dont la largeur est calculable sont plafonnées à 195 pixels. Les expansions dynamiques inconnues ne permettent pas cette garantie. Les limites de hauteur des nouveaux textes ne sont pas établies : aucune limite de lignes n’est revendiquée pour eux. Le rapport `reports/relecture-alpha-119.json` liste les textes à revoir, leurs lignes et les largeurs connues. Plusieurs textes excèdent quatre lignes ; certains champs contiennent plusieurs pages séparées par FF20. Les anciennes limites de quatre ou six lignes restent appliquées aux entrées précédentes.

Aucun essai en émulateur effectué. Contrôler les fenêtres, les pages, les noms longs, les accents et les transitions avant diffusion comme version jouable.

- Base JP CYJJ révision 00, CRC32 `1306A2ED`.
- Résultat CRC32 `573F11A6`, SHA-256 `4f8c41f3fdd8d628d0a52d52c86ab00b364fad08c938c5eaa1a9df9a9372649c`.
- Patch : 159328 octets, SHA-256 `b2da266b49fbca6e897f2887a825a851a4bdeb1e1d1fefbe7726fd5d15677ad9`.
- Manifeste : [alpha-119.json](../translations/alpha-119.json).
- Rapport de build : [build-alpha-119.json](../reports/build-alpha-119.json).
