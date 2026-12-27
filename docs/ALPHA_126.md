# Alpha 126 — Contour des lettres accentuées

Les accents des glyphes français ajoutés étaient dessinés avec des traits trop fins et apparaissaient blancs sans contour sombre. Les marques grave, aiguë, circonflexe, tréma et cédille ont été épaissies dans la génération NFTR pour correspondre au rendu des lettres existantes.

ROM CRC32 `139E0364`, SHA-256 `0f06cd9a85d6f6d201271fcf625b0c51974362a80355db7fdb8b862b02aa5389`. Patch : 203117 octets, SHA-256 `46fc8acedf85ca7ee11db7feb4000078d1aa4ee078e7a3211db60fee99e87d4f`. Reconstruction et réapplication vérifiées.

Le rendu doit être confirmé dans melonDS sur plusieurs lettres accentuées : é, è, ê, ë, à, ç, ï, ô, ù et leurs majuscules.
