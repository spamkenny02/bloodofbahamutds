# Alpha 08 · Introduction

Cette version cumulative porte 51 entrées et ajoute cinq champs événementiels au début du récit. Ils traduisent le monde qui a perdu ses continents, l’existence des royaumes bâtis auprès des géants endormis, leur réveil, la fuite des peuples et une réplique de Gigant. Les textes français s’appuient sur le sens japonais et les contrôles présents dans les références anglaises.

Les cinq nouveaux champs contiennent les empreintes des octets source. Quatre lignes sont limitées à 200 pixels dans le manifeste et ces seuils passent le contrôle. Les longueurs ont été ajustées par sauts de ligne. Le champ de Gigant contient le marqueur FF12, dont l’expansion dépend du jeu et n’est donc pas mesurable avec les seules métriques NFTR. Aucun seuil n’est appliqué à cette ligne.

Le manifeste cumulatif se trouve dans [translations/alpha-08.json](../translations/alpha-08.json). Le test correspondant est `python tests/check_alpha08.py jp.nds build/fr-alpha-08.nds`.

Le test vérifie les cinq sources JP, les limites, le maintien des ressources, les 51 éditions cumulées et la reconstruction déterministe. Le patch décodé correspond à la ROM reconstruite.

- ROM JP CRC32 `1306A2ED`.
- ROM Alpha 08 CRC32 `DE1EA19A`, SHA-256 `643d3f579852a9b0bb44e7759e1b8a69b80fa64fc8d702dead6bbb9678b424a6`.
- Patch xdelta3 de 4 854 octets, SHA-256 `455a2f64246af4e434d53c0518417878598ad4520e1eaebc968d007f118d0346`.

Les premières répliques Alpha 05 ont été observées en melonDS. Les cinq ajouts d’Alpha 08 sont testés structurellement, pas encore observés en émulation.
