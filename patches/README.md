# Patch courant

Seul le patch le plus récent est conservé sur la branche principale.

- [Blood of Bahamut FR — Alpha 133](bahamut-fr-alpha-133.xdelta)
- Base japonaise CYJJ révision 00 : CRC32 `1306A2ED`.
- Résultat : CRC32 `D3A5EFB3`.
- SHA-256 du patch : `0875c24d948967f75e723e581d9b85a84c0561dcdb8306de4812574ecd1fcedf`.

Le patch courant utilise VCDIFF sans compression secondaire LZMA et sans en-tête applicatif, pour les interfaces Xdelta qui ne prennent pas LZMA en charge. La ROM obtenue est identique à l’Alpha 133 initiale.

Les versions précédentes restent disponibles dans les tags Git correspondants. Les anciens rapports et outils sont conservés pour la traçabilité et la reconstruction.
