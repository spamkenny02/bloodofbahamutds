# Alpha 09 · Tutoriel de déplacement et d’attaque

Six champs du tutoriel de départ sont ajoutés au manifeste cumulatif. Ils couvrent les titres « Déplacement » et « Attaque », les commandes à la croix et au stylet, l’alternance automatique entre les attaques à distance et au corps à corps, puis le comportement du géant face à la personne qui l’attaque.

Le manifeste inclut les empreintes source JP pour les six champs. Le test compare les séquences de contrôles et impose des lignes de 200 pixels maximum pour les quatre consignes. Les deux titres n’ont pas de limite d’écran déclarée. Le texte du tutoriel reste à observer en jeu.

Manifeste cumulatif : [translations/alpha-09.json](../translations/alpha-09.json). Test : `python tests/check_alpha09.py jp.nds build/fr-alpha-09.nds`.

- 57 entrées cumulées.
- ROM CRC32 `D889114E`, SHA-256 `9c9a5a55aa1f3e24c117a8bc0b47de7ba706c412f74a7c14ae32891c92f7e36f`.
- Patch xdelta3 de 5 192 octets, SHA-256 `60d8827b8a97d0a1997262580ef32cc503b8f198e6fa421b69bf6cd5d6dbbfcc`.

Le build répété est identique et le patch décodé reproduit la ROM. Les tests Alpha 01 à 08 passent toujours. Les nouveaux champs Alpha 09 n’ont pas encore été vus en émulation.
