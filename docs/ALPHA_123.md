# Alpha 123 — Reflow du bloc d’introduction

La vidéo melonDS a montré des débordements dans le bloc `data/event/event_txt.dpk/11f0e92a`. Toutes les répliques de ce bloc sont maintenant contrôlées et reformatées pour des lignes courtes. Les codes de contrôle sont conservés.

L’audit global trouve encore des candidates au-dessus de 160 px dans d’autres banques événementielles. Les fenêtres n’ayant pas toutes la même largeur, ces lignes sont listées dans `reports/event-width-audit-alpha-123.json` au lieu d’être coupées automatiquement sans contexte.

ROM CRC32 `9371D930`, SHA-256 `a9ec5e412d4251b66f4efadb58d7875de8eb202f7ecd47888c0525a662d37461`. Patch : 200578 octets, SHA-256 `a733ecfbbffff2868966a703c8de31ba5994f7882b6a1859a9e8fa40bdea51ef`.

Aucun nouvel essai en émulateur : revoir les banques listées écran par écran.
