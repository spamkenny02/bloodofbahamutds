# Patch courant

Seul le patch le plus récent est conservé sur la branche principale.

- [Blood of Bahamut FR — Alpha 129](bahamut-fr-alpha-129.xdelta)
- Base japonaise CYJJ révision 00 : CRC32 `1306A2ED`.
- Résultat : CRC32 `081745A2`.
- SHA-256 du patch : `ae35914a5c84f14e9cc5d81c6dace50a32d025d8b77c08d1c1f1c1abbfde37e9`.

Le patch courant utilise VCDIFF sans compression secondaire LZMA et sans en-tête applicatif, pour les interfaces Xdelta qui ne prennent pas LZMA en charge. La ROM obtenue est identique à l’Alpha 129 initiale.

Les versions précédentes restent disponibles dans les tags Git correspondants. Les anciens rapports et outils sont conservés pour la traçabilité et la reconstruction.
