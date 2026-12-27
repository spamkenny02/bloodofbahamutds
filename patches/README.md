# Patch courant

Seul le patch le plus récent est conservé sur la branche principale.

- [Blood of Bahamut FR — Alpha 137](bahamut-fr-alpha-137.xdelta)
- Base japonaise CYJJ révision 00 : CRC32 `1306A2ED`.
- Résultat : CRC32 `9EC0A808`.
- SHA-256 du patch : `f42776b4ebd9f3aa920806b77c1c795cd5473789c45d74c888f41ab9d45371f0`.

Le patch courant utilise VCDIFF sans compression secondaire LZMA et sans en-tête applicatif, pour les interfaces Xdelta qui ne prennent pas LZMA en charge. La ROM obtenue est identique à l’Alpha 137 initiale.

Les versions précédentes restent disponibles dans les tags Git correspondants. Les anciens rapports et outils sont conservés pour la traçabilité et la reconstruction.
