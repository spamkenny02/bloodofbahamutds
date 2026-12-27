# Blood of Bahamut FR · Alpha 131

Version expérimentale française : **192 crédits relus**, dont 188 entrées conservées et quatre mentions traduites ; **164 champs d’objets relus** et corrections ciblées des brouillons. Le catalogue contient 5 164 entrées FR. Les autres brouillons, les images et le rendu en jeu restent à vérifier.

## Appliquer le patch

[Télécharger le dernier patch — Alpha 131](patches/bahamut-fr-alpha-131.xdelta), **sans compression secondaire LZMA**. Le dossier `patches/` conserve uniquement cette version ; les anciennes restent accessibles dans les tags historiques.

Utiliser la ROM japonaise CYJJ révision 00 de 64 Mio, CRC32 `1306A2ED`, SHA-256 `9346f91a85eee01ea10e4ca807c69740b82f378692da273f27895c06ae750319`.

```powershell
xdelta3 -d -s jp.nds patches/bahamut-fr-alpha-131.xdelta fr-alpha-131.nds
Get-FileHash -Algorithm SHA256 fr-alpha-131.nds
```

Résultat attendu : CRC32 `EA776761`, SHA-256 `7bfc66633be0c8cb0836656c81eb330af5315117ec7d7479e6f459d1f146cbd2`.

## Nouveautés Alpha 131

Corrections de mise en page observées sur l’écran **MISSION CLEAR!** dans MelonDS (voir [docs/ALPHA_131.md](docs/ALPHA_131.md) et [reports/corrections-alpha-131.json](reports/corrections-alpha-131.json)) :
- `data/text/txt_quest.dtx/1814b41a/0` : `1-1 L’invocateur du destin` (`176 px`) → `1-1 L’élu du destin` (`125 px`), ne déborde plus du cadre supérieur.
- `data/text/txt_menu.dtx/1824448e/0` : `Temps réalisé` (`85 px`) → `Temps` (`38 px`), ne chevauche plus le chrono `01:26`.
- `data/text/txt_menu.dtx/1823cffe/0` : `Prochain niveau` (`102 px`) → `Niv. suiv.` (`61 px`), ne chevauche plus la barre de progression.

## Correctif graphique conservé (Alpha 129)

Les trois polices NFTR de `data/font.dpk` encodent le contour noir directement dans le bitmap `PLGC` 2 bpp avec la valeur de pixel **`1`** en voisinage 8-connexe autour du blanc **`2`**. `tools/french_font.py` génère ce contour pour les 36 glyphes français dans les trois NFTR.

## Reconstruire et vérifier

Python 3.11 ou ultérieur ; outils Python utilisant la bibliothèque standard. Fournir localement les bases JP et EN v1.07 pour les vérifications du catalogue.

```powershell
python tools/build_localization.py jp.nds translations/alpha-130.json fr-reconstruit.nds
```

[Récapitulatif Alpha 130](docs/ALPHA_130.md) · [Récapitulatif Alpha 121](docs/ALPHA_121.md) · [Manifeste](translations/alpha-130.json) · [Progression](docs/TRANSLATION_PROGRESS.md) · [Glossaire](glossary/GLOSSARY.md)

Contrôles automatiques réussis (0 caractère japonais, 0 fuite anglaise, 0 double espace, 0 balise de nom collée, 0 ligne > 195 px, 3 NFTR avec contour `1` intact, patch `xdelta3` réappliqué octet par octet). **Confirmation visuelle finale dans MelonDS recommandée** pour la scène `123d4215` et l’introduction. Archives publiques sans ROM ni sauvegarde.
