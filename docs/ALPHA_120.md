# Alpha 120 — Brouillons français, lot 10/10

Ce lot renseigne 239 entrées supplémentaires. Le manifeste contient 5160 entrées en français : les 2 763 entrées de l’Alpha 110 conservées exactement et 2397 entrées issues de la nouvelle passe provisoire. Les identifiants, nombres et libellés déjà identiques après encodage peuvent ne produire aucun changement binaire.

**Statut : brouillons à relire.** La traduction locale automatisée a reçu des corrections ponctuelles de vocabulaire, ponctuation, noms d’attaques et sens. Elle n’a pas reçu de révision linguistique exhaustive. Ce build ne constitue pas une traduction professionnelle finalisée ni une validation de jouabilité complète.

## Périmètre du lot

- `data/event/event_txt.dpk` : 239 entrées.

## Vérification technique

Conservation exacte du manifeste précédent, comparaison des textes encodés et des champs non modifiés avec les ROMs, sections ARM9/ARM7/overlays/FNT conservées, 1 245 références de scripts, reconstruction déterministe et patch réappliqué identique. Les contrôles hors sauts de ligne sont conservés dans le même ordre.

Les lignes dont la largeur est calculable sont plafonnées à 195 pixels. Les expansions dynamiques inconnues ne permettent pas cette garantie. Les limites de hauteur des nouveaux textes ne sont pas établies : aucune limite de lignes n’est revendiquée pour eux. Le rapport `reports/relecture-alpha-120.json` liste les textes à revoir, leurs lignes et les largeurs connues. Plusieurs textes excèdent quatre lignes ; certains champs contiennent plusieurs pages séparées par FF20. Les anciennes limites de quatre ou six lignes restent appliquées aux entrées précédentes.

Aucun essai en émulateur effectué. Contrôler les fenêtres, les pages, les noms longs, les accents et les transitions avant diffusion comme version jouable.

- Base JP CYJJ révision 00, CRC32 `1306A2ED`.
- Résultat CRC32 `19CB88B2`, SHA-256 `04128fb729a1045e06b12af391a9650f5132ac31796b0c94b9d79a8dc772256b`.
- Patch : 161427 octets, SHA-256 `75ca22277ea9c790b15efaebf056ef565e7e5cecb92a50898cb25e60d4485e91`.
- Manifeste : [alpha-120.json](../translations/alpha-120.json).
- Rapport de build : [build-alpha-120.json](../reports/build-alpha-120.json).

## Couverture du catalogue

Les 2 397 entrées encore « à traduire » dans l’Alpha 110 sont toutes renseignées, dont 1 477 champs événementiels et 231 champs de débogage. Le statut technique « traduit » indique la présence d’un champ FR ; il ne signifie pas « relu » ou « validé en jeu ».

Le catalogue comporte 7 642 entrées : 5 160 renseignées en français, 835 vides ou espaces, 725 contrôles seuls conservés, 730 cellules de clavier japonais conservées et 192 crédits encore à revoir. Les images, exécutables et ressources non indexées ne sont pas couverts par ce décompte. La couverture globale du jeu reste indéterminée.
