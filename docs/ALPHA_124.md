# Alpha 124 — Clavier alphanumérique français

Le clavier de saisie français ne conserve plus les pages hiragana, katakana, kanji et symboles. Les 88 cellules des groupes chiffres et lettres latines sont conservées ; les 687 autres cellules `txt_input.dtx` sont vidées. Le premier onglet est libellé `AlphaNum.` et les quatre onglets japonais sont masqués.

Les libellés `Valider` et `Retour` restent français. La taille des textes de l’écran est inchangée dans cette passe ; les libellés d’onglet sont courts et tiennent dans leurs cases.

ROM CRC32 `8DB9CB4B`, SHA-256 `81433165670a88bfa934f7f1212ccd3154c829cb200300aa2ebac4ba1c61f2ad`. Patch : 203122 octets, SHA-256 `2a9b81b810e3f6a51c561a20843c2d7b077d8af500275bd87ad5caba5d7ae22b`. Reconstruction et réapplication du patch vérifiées octet pour octet avec xdelta3 3.0.11.

Le fonctionnement visuel et la navigation réelle doivent encore être vérifiés dans melonDS : vider les cellules conserve la grille mais ne redessine pas les cadres graphiques et ne modifie pas le code de navigation.
