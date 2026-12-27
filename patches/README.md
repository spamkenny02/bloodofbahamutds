# Patch courant

Seul le patch le plus récent est conservé sur la branche principale.

- [Blood of Bahamut FR — Alpha 135](bahamut-fr-alpha-135.xdelta)
- Base japonaise CYJJ révision 00 : CRC32 `1306A2ED`.
- Résultat : CRC32 `364E7319`.
- SHA-256 du patch : `8751a57403265b32b976501e2b3197a80b43ca22161ce9b3968fd816d93a8c75`.

Le patch courant utilise VCDIFF sans compression secondaire LZMA et sans en-tête applicatif, pour les interfaces Xdelta qui ne prennent pas LZMA en charge. La ROM obtenue est identique à l’Alpha 135 initiale.

Les versions précédentes restent disponibles dans les tags Git correspondants. Les anciens rapports et outils sont conservés pour la traçabilité et la reconstruction.
