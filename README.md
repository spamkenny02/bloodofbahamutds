# Blood of Bahamut FR · Alpha 130

Version expérimentale française : **192 crédits relus**, dont 188 entrées conservées et quatre mentions traduites ; **164 champs d’objets relus** et corrections ciblées des brouillons. Le catalogue contient 5 164 entrées FR. Les autres brouillons, les images et le rendu en jeu restent à vérifier.

## Appliquer le patch

[Télécharger le dernier patch — Alpha 130](patches/bahamut-fr-alpha-130.xdelta), **sans compression secondaire LZMA**. Le dossier `patches/` conserve uniquement cette version ; les anciennes restent accessibles dans les tags historiques.

Utiliser la ROM japonaise CYJJ révision 00 de 64 Mio, CRC32 `1306A2ED`, SHA-256 `9346f91a85eee01ea10e4ca807c69740b82f378692da273f27895c06ae750319`.

```powershell
xdelta3 -d -s jp.nds patches/bahamut-fr-alpha-130.xdelta fr-alpha-130.nds
Get-FileHash -Algorithm SHA256 fr-alpha-130.nds
```

Résultat attendu : CRC32 `5D0FDAB0`, SHA-256 `97b887136cbb8fc73a0fcd44f31fbcd0f9e215bff6b7d9694d3cd8a2a122da59`.

## Nouveautés Alpha 130

52 entrées corrigées depuis Alpha 129 (voir [docs/ALPHA_130.md](docs/ALPHA_130.md) et [reports/corrections-alpha-130.json](reports/corrections-alpha-130.json)) :
- **5 dialogues encore en anglais** dans `data/event/event_txt.dpk/123d4215/` (`103`, `104`, `105`, `106`, `110`) traduits depuis le japonais + **1 réplique réécrite** (`108`).
- **1 libellé de menu dépassant 200 px** corrigé (`txt_menu.dtx/182492c2/0` : `208 px` → `168 px`).
- **11 dialogues à balise de nom corrompue** relus et réécrits depuis le japonais (dont `11f0e92a/43/1` et `11f0e92a/45/1` de l’introduction).
- **34 espacements manquants** rétablis autour des balises de nom `<FF5X><FF30>...`.

## Correctif graphique conservé (Alpha 129)

Les trois polices NFTR de `data/font.dpk` encodent le contour noir directement dans le bitmap `PLGC` 2 bpp avec la valeur de pixel **`1`** en voisinage 8-connexe autour du blanc **`2`**. `tools/french_font.py` génère ce contour pour les 36 glyphes français dans les trois NFTR.

## Reconstruire et vérifier

Python 3.11 ou ultérieur ; outils Python utilisant la bibliothèque standard. Fournir localement les bases JP et EN v1.07 pour les vérifications du catalogue.

```powershell
python tools/build_localization.py jp.nds translations/alpha-130.json fr-reconstruit.nds
```

[Récapitulatif Alpha 130](docs/ALPHA_130.md) · [Récapitulatif Alpha 121](docs/ALPHA_121.md) · [Manifeste](translations/alpha-130.json) · [Progression](docs/TRANSLATION_PROGRESS.md) · [Glossaire](glossary/GLOSSARY.md)

Contrôles automatiques réussis (0 caractère japonais, 0 fuite anglaise, 0 double espace, 0 balise de nom collée, 0 ligne > 195 px, 3 NFTR avec contour `1` intact, patch `xdelta3` réappliqué octet par octet). **Confirmation visuelle finale dans MelonDS recommandée** pour la scène `123d4215` et l’introduction. Archives publiques sans ROM ni sauvegarde.
