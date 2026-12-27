# Blood of Bahamut FR · Alpha 137

Version expérimentale française : **192 crédits relus**, dont 188 entrées conservées et quatre mentions traduites ; **164 champs d’objets relus** et corrections ciblées des brouillons. Le catalogue contient 5 164 entrées FR. Les autres brouillons, les images et le rendu en jeu restent à vérifier.

## Appliquer le patch

[Télécharger le dernier patch — Alpha 137](patches/bahamut-fr-alpha-137.xdelta), **sans compression secondaire LZMA**. Le dossier `patches/` conserve uniquement cette version ; les anciennes restent accessibles dans les tags historiques.

Utiliser la ROM japonaise CYJJ révision 00 de 64 Mio, CRC32 `1306A2ED`, SHA-256 `9346f91a85eee01ea10e4ca807c69740b82f378692da273f27895c06ae750319`.

```powershell
xdelta3 -d -s jp.nds patches/bahamut-fr-alpha-137.xdelta fr-alpha-137.nds
Get-FileHash -Algorithm SHA256 fr-alpha-137.nds
```

Résultat attendu : CRC32 `9EC0A808`, SHA-256 `030db6acc78cde1ecb5c00ce781ffa738d170cf76d61d9cca9a9e985d69da31f`.

## Nouveautés Alpha 137

Corrections de texte sur l’écran du clavier de saisie (voir [docs/ALPHA_137.md](docs/ALPHA_137.md)) :
- `data/text/txt_menu.dtx/18261980/0` : `AlphaNum.` (`63 px`) → `A/1` (`26 px`), rentre dans l’onglet gauche.
- `data/text/txt_menu.dtx/1823cf6d/0` : `Valider` (`45 px`) → `OK` (`18 px`), rentre proprement dans le bouton.
- `SPACE`, `BACK` et les 4 touches grises (`゛`, `゜`, `カナ`, `小字`) sont des **éléments graphiques** (sprites/tuiles) et non des chaînes `.dtx`.

## Correctif graphique conservé (Alpha 129)

Les trois polices NFTR de `data/font.dpk` encodent le contour noir directement dans le bitmap `PLGC` 2 bpp avec la valeur de pixel **`1`** en voisinage 8-connexe autour du blanc **`2`**. `tools/french_font.py` génère ce contour pour les 36 glyphes français dans les trois NFTR.

## Reconstruire et vérifier

Python 3.11 ou ultérieur ; outils Python utilisant la bibliothèque standard. Fournir localement les bases JP et EN v1.07 pour les vérifications du catalogue.

```powershell
python tools/build_localization.py jp.nds translations/alpha-130.json fr-reconstruit.nds
```

[Récapitulatif Alpha 130](docs/ALPHA_130.md) · [Récapitulatif Alpha 121](docs/ALPHA_121.md) · [Manifeste](translations/alpha-130.json) · [Progression](docs/TRANSLATION_PROGRESS.md) · [Glossaire](glossary/GLOSSARY.md)

Contrôles automatiques réussis (0 caractère japonais, 0 fuite anglaise, 0 double espace, 0 balise de nom collée, 0 ligne > 195 px, 3 NFTR avec contour `1` intact, patch `xdelta3` réappliqué octet par octet). **Confirmation visuelle finale dans MelonDS recommandée** pour la scène `123d4215` et l’introduction. Archives publiques sans ROM ni sauvegarde.
