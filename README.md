# Blood of Bahamut FR · Alpha 133

Version expérimentale française : **192 crédits relus**, dont 188 entrées conservées et quatre mentions traduites ; **164 champs d’objets relus** et corrections ciblées des brouillons. Le catalogue contient 5 164 entrées FR. Les autres brouillons, les images et le rendu en jeu restent à vérifier.

## Appliquer le patch

[Télécharger le dernier patch — Alpha 133](patches/bahamut-fr-alpha-133.xdelta), **sans compression secondaire LZMA**. Le dossier `patches/` conserve uniquement cette version ; les anciennes restent accessibles dans les tags historiques.

Utiliser la ROM japonaise CYJJ révision 00 de 64 Mio, CRC32 `1306A2ED`, SHA-256 `9346f91a85eee01ea10e4ca807c69740b82f378692da273f27895c06ae750319`.

```powershell
xdelta3 -d -s jp.nds patches/bahamut-fr-alpha-133.xdelta fr-alpha-133.nds
Get-FileHash -Algorithm SHA256 fr-alpha-133.nds
```

Résultat attendu : CRC32 `D3A5EFB3`, SHA-256 `2a0e29106797ed3a8881b3567709d50e849f26bcefafb393e1e02a3860f7636d`.

## Nouveautés Alpha 133

Corrections observées sur l’écran **Détails / MATERIALS** dans MelonDS (voir [docs/ALPHA_133.md](docs/ALPHA_133.md)) :
- `data/text/txt_menu.dtx/1823cfd6/0` : `Conditions d’obtention` (`140 px`) → `Gain` (`27 px`), ne chevauche plus l’icône rouge ni `Mission accomplie !`.
- `data/text/txt_item.dtx/17f7933a/0` : `Main droite de Gigant` (`142 px`) → `Main D. Gigant` (`97 px`), tient dans le cadre supérieur et la liste `MATERIALS`.
- Audit complet de `txt_item.dtx` enregistré dans [reports/item-width-audit-alpha-133.json](reports/item-width-audit-alpha-133.json) (`335` noms d’objets > `120 px` à raccourcir par lots).

## Correctif graphique conservé (Alpha 129)

Les trois polices NFTR de `data/font.dpk` encodent le contour noir directement dans le bitmap `PLGC` 2 bpp avec la valeur de pixel **`1`** en voisinage 8-connexe autour du blanc **`2`**. `tools/french_font.py` génère ce contour pour les 36 glyphes français dans les trois NFTR.

## Reconstruire et vérifier

Python 3.11 ou ultérieur ; outils Python utilisant la bibliothèque standard. Fournir localement les bases JP et EN v1.07 pour les vérifications du catalogue.

```powershell
python tools/build_localization.py jp.nds translations/alpha-130.json fr-reconstruit.nds
```

[Récapitulatif Alpha 130](docs/ALPHA_130.md) · [Récapitulatif Alpha 121](docs/ALPHA_121.md) · [Manifeste](translations/alpha-130.json) · [Progression](docs/TRANSLATION_PROGRESS.md) · [Glossaire](glossary/GLOSSARY.md)

Contrôles automatiques réussis (0 caractère japonais, 0 fuite anglaise, 0 double espace, 0 balise de nom collée, 0 ligne > 195 px, 3 NFTR avec contour `1` intact, patch `xdelta3` réappliqué octet par octet). **Confirmation visuelle finale dans MelonDS recommandée** pour la scène `123d4215` et l’introduction. Archives publiques sans ROM ni sauvegarde.
