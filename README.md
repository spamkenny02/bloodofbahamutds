# Blood of Bahamut FR · Alpha 132

Version expérimentale française : **192 crédits relus**, dont 188 entrées conservées et quatre mentions traduites ; **164 champs d’objets relus** et corrections ciblées des brouillons. Le catalogue contient 5 164 entrées FR. Les autres brouillons, les images et le rendu en jeu restent à vérifier.

## Appliquer le patch

[Télécharger le dernier patch — Alpha 132](patches/bahamut-fr-alpha-132.xdelta), **sans compression secondaire LZMA**. Le dossier `patches/` conserve uniquement cette version ; les anciennes restent accessibles dans les tags historiques.

Utiliser la ROM japonaise CYJJ révision 00 de 64 Mio, CRC32 `1306A2ED`, SHA-256 `9346f91a85eee01ea10e4ca807c69740b82f378692da273f27895c06ae750319`.

```powershell
xdelta3 -d -s jp.nds patches/bahamut-fr-alpha-132.xdelta fr-alpha-132.nds
Get-FileHash -Algorithm SHA256 fr-alpha-132.nds
```

Résultat attendu : CRC32 `CC699D4F`, SHA-256 `46ece27e8f54c67052737a96b880c412ecf6a00f172920663c3e92781a7ecf8e`.

## Nouveautés Alpha 132

- **36 entrées de `data/text/txt_log.dtx`** raccourcies pour tenir sur **1 seule ligne ≤ 184 px** (largeur vérifiée dans MelonDS sur `Cœur détruit : main droite !`), éliminant tous les `!` orphelins sur une seconde ligne et les risques de débordement sur la barre de défilement.
- **133/133** journaux de combat validés sur 1 ligne ≤ `184 px` (voir [docs/ALPHA_132.md](docs/ALPHA_132.md) et [reports/corrections-alpha-132.json](reports/corrections-alpha-132.json)).

## Correctif graphique conservé (Alpha 129)

Les trois polices NFTR de `data/font.dpk` encodent le contour noir directement dans le bitmap `PLGC` 2 bpp avec la valeur de pixel **`1`** en voisinage 8-connexe autour du blanc **`2`**. `tools/french_font.py` génère ce contour pour les 36 glyphes français dans les trois NFTR.

## Reconstruire et vérifier

Python 3.11 ou ultérieur ; outils Python utilisant la bibliothèque standard. Fournir localement les bases JP et EN v1.07 pour les vérifications du catalogue.

```powershell
python tools/build_localization.py jp.nds translations/alpha-130.json fr-reconstruit.nds
```

[Récapitulatif Alpha 130](docs/ALPHA_130.md) · [Récapitulatif Alpha 121](docs/ALPHA_121.md) · [Manifeste](translations/alpha-130.json) · [Progression](docs/TRANSLATION_PROGRESS.md) · [Glossaire](glossary/GLOSSARY.md)

Contrôles automatiques réussis (0 caractère japonais, 0 fuite anglaise, 0 double espace, 0 balise de nom collée, 0 ligne > 195 px, 3 NFTR avec contour `1` intact, patch `xdelta3` réappliqué octet par octet). **Confirmation visuelle finale dans MelonDS recommandée** pour la scène `123d4215` et l’introduction. Archives publiques sans ROM ni sauvegarde.
