# Patch courant

Seul le patch le plus récent est conservé sur la branche principale.

- [Blood of Bahamut FR — Alpha 138](bahamut-fr-alpha-138.xdelta)
- Base japonaise CYJJ révision 00 : CRC32 `1306A2ED`.
- Résultat : CRC32 `3014922E`.
- SHA-256 du patch : `76675ad5588b23377a4249864751913de85bd833f5099ac07f197c7a59b27c77`.

Le patch courant utilise VCDIFF sans compression secondaire LZMA et sans en-tête applicatif, pour les interfaces Xdelta qui ne prennent pas LZMA en charge. La ROM obtenue est identique à l’Alpha 138 initiale.

Les versions précédentes restent disponibles dans les tags Git correspondants. Les anciens rapports et outils sont conservés pour la traçabilité et la reconstruction.
