# Alpha 11 · Saisie et confirmations

Cette version cumulative ajoute 15 champs DTX aux 63 entrées Alpha 10, conservées sans modification. Elle compte 60 champs DTX et 18 champs événementiels, soit 78 entrées.

Les textes couvrent le nom indisponible, la confirmation du nom, les catégories Hiragana, Katakana, Kanji 1 à 3 et alphanumérique du clavier japonais, les libellés Solo, Multi (hôte), Multi (invité), l’avertissement de sauvegarde existante, l’état de pause et la sortie du groupe. Les onglets décrivent le clavier de la base japonaise ; cette version ne remplace pas ses caractères par un clavier français. L’anglais était une référence secondaire, le japonais reste la source.

Chaque ajout contient ses octets japonais dans brut_hex et un plafond prudent de 195 pixels et quatre lignes. Les lignes calculées mesurent de 25 à 175 pixels. Ces seuils ne constituent pas une mesure des fenêtres réelles. Les codes de contrôle hors saut de ligne sont conservés.

## Vérification automatique

Le test vérifie les 78 textes encodés, chaque champ non modifié, la conservation exacte des 63 entrées Alpha 10, les 15 sources japonaises, les sections exécutables et FNT, les 1 245 références de scripts et la reconstruction déterministe. Un dialogue de cinq lignes et les limites invalides sont refusés sans création de sortie. Le patch xdelta est décodé et comparé à l’image reconstruite.

- Base JP CRC32 `1306A2ED`.
- ROM Alpha 11 CRC32 `DDA9E3B3`, SHA-256 `5f8c0123733f2f665062781b7514b3df0dc7157a1c148d7a17c840878ed4a856`.
- Patch de 5 654 octets, SHA-256 `07de1cce581e05eb22e1d0179acd258705a6a8dfdab5dff722a91e3c7687e400`.

Le manifeste est translations/alpha-11.json et le rapport des largeurs reports/build-alpha-11.json. Commande du test : python tests/check_alpha11.py jp.nds build/fr-alpha-11.nds.

## Validation manuelle

À la demande du mainteneur, aucun essai melonDS n’a été exécuté pour cette version. Les nouveaux textes n’ont pas de validation visuelle annoncée. La fiche TEST_MANUEL_ALPHA_11.md fournit les écrans à parcourir et les résultats à relever. Les observations héritées d’Alpha 05 ne valident pas le build Alpha 11.
