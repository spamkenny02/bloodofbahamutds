# Blood of Bahamut FR · Alpha 129

Version expérimentale française : **192 crédits relus**, dont 188 entrées conservées et quatre mentions traduites ; **164 champs d’objets relus** et corrections ciblées des brouillons. Le catalogue contient 5 164 entrées FR. Les autres brouillons, les images et le rendu en jeu restent à vérifier.

## Appliquer le patch

[Télécharger le dernier patch — Alpha 129](patches/bahamut-fr-alpha-129.xdelta), **sans compression secondaire LZMA**. Le dossier `patches/` conserve uniquement cette version ; les anciennes restent accessibles dans les tags historiques.

Utiliser la ROM japonaise CYJJ révision 00 de 64 Mio, CRC32 `1306A2ED`, SHA-256 `9346f91a85eee01ea10e4ca807c69740b82f378692da273f27895c06ae750319`.

```powershell
xdelta3 -d -s jp.nds patches/bahamut-fr-alpha-129.xdelta fr-alpha-129.nds
Get-FileHash -Algorithm SHA256 fr-alpha-129.nds
```

Résultat attendu : CRC32 `081745A2`, SHA-256 `4b5835339923624373fa14d57e8cea03fdf91b8be308520027b54540fed83e33`.

## Diagnostic et correctif (Alpha 129)

Dans les trois polices NFTR de `data/font.dpk` (clé `1` : 11×12, clé `2` : 15×14, clé `3` : 12×12, toutes encodées en 2 bpp), le moteur DS **ne génère aucun contour dynamiquement** : le contour noir est encodé directement dans le bitmap `PLGC` par la valeur de pixel **`1`** en voisinage 8-connexe autour de chaque pixel blanc **`2`** (la valeur `3` n’est jamais utilisée).

Jusqu’à l’Alpha 128, `tools/french_font.py` n’émettait que les valeurs `0` (transparent) et `2` (blanc), sans aucun pixel de contour `1`. Les essais d’épaississement, de pont et de décalage vertical des accents ne pouvaient donc pas corriger le défaut.

Alpha 129 rétablit les motifs d’accents fins d’Alpha 05 et ajoute automatiquement le contour noir 8-connexe (valeur `1`) sur les 36 glyphes français dans les trois NFTR, tout en conservant les largeurs et les glyphes natifs intacts.

## Reconstruire et vérifier

Python 3.11 ou ultérieur ; outils Python utilisant la bibliothèque standard. Fournir localement les bases JP et EN v1.07 pour les vérifications du catalogue.

```powershell
python tools/build_localization.py jp.nds translations/alpha-129.json fr-reconstruit.nds
python tests/check_release.py 121 jp.nds fr-reconstruit.nds
python tests/check_alpha121_review.py jp.nds en.nds fr-reconstruit.nds
python tests/check_workspace.py jp.nds en.nds fr-reconstruit.nds 121
```

[Récapitulatif et limites](docs/ALPHA_121.md) · [Relecture des crédits](docs/CREDITS_RELECTURE_ALPHA_121.md) · [Manifeste](translations/alpha-129.json) · [Progression](docs/TRANSLATION_PROGRESS.md) · [Traduction en lot](docs/TRADUCTION_EN_LOT.md)

Contrôles automatiques et rendu bitmap des trois NFTR vérifiés ; patch `xdelta3` réappliqué octet par octet. **Vérification visuelle en jeu dans MelonDS recommandée** pour confirmer la scène du prologue. Archives publiques sans ROM ni sauvegarde.
