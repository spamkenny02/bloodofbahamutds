# Alpha 127 — Liaison des accents au contour

L’Alpha 126 épaississait les accents mais ils restaient visuellement blancs : ils formaient un composant séparé, sans liaison avec le corps de la lettre. Un pixel de jonction est maintenant ajouté aux minuscules accentuées afin que le moteur applique le même contour sombre à toute la lettre.

ROM CRC32 `0E53207B`, SHA-256 `855ac26163ad0f3b3b5706f3863cde3e56a1e820d99d0397e7c10f494aff7fda`. Patch : 203109 octets, SHA-256 `b9870cf0d35b935ff5719db9bd59e9b073780f1950aa0ee2f5e53cd3abad45a7`. Réapplication vérifiée.

À confirmer dans melonDS sur `é`, `è`, `ê`, `ë`, `à`, `ç`, `ï`, `ô`, `ù` et les majuscules.
