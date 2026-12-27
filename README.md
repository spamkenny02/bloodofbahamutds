# Blood of Bahamut FR · Alpha 134

Version expérimentale française : **192 crédits relus**, dont 188 entrées conservées et quatre mentions traduites ; **164 champs d’objets relus** et corrections ciblées des brouillons. Le catalogue contient 5 164 entrées FR. Les autres brouillons, les images et le rendu en jeu restent à vérifier.

## Appliquer le patch

[Télécharger le dernier patch — Alpha 134](patches/bahamut-fr-alpha-134.xdelta), **sans compression secondaire LZMA**. Le dossier `patches/` conserve uniquement cette version ; les anciennes restent accessibles dans les tags historiques.

Utiliser la ROM japonaise CYJJ révision 00 de 64 Mio, CRC32 `1306A2ED`, SHA-256 `9346f91a85eee01ea10e4ca807c69740b82f378692da273f27895c06ae750319`.

```powershell
xdelta3 -d -s jp.nds patches/bahamut-fr-alpha-134.xdelta fr-alpha-134.nds
Get-FileHash -Algorithm SHA256 fr-alpha-134.nds
```

Résultat attendu : CRC32 `C78B3BF0`, SHA-256 `00661d205a93a49bad2dbca3c04fc54ec18ba0e8243d2b15dfaecba8520604c8`.

## Nouveautés Alpha 134

- Contournement propre du bug de superposition `<FF20>` sur la réplique d’introduction `data/event/event_txt.dpk/11f0e92a/28/1` : regroupement sur **une seule page de 3 lignes courtes** (`[131, 127, 132] px`), supprimant définitivement le recouvrement et le décalage dans le cartouche supérieur.
- Exception explicite (`autoriser_suppression_ff20: true`) dans `tools/build_localization.py` : la validation stricte des codes de contrôle reste active sur toutes les autres entrées. Voir [docs/ALPHA_134.md](docs/ALPHA_134.md).

## Correctif graphique conservé (Alpha 129)

Les trois polices NFTR de `data/font.dpk` encodent le contour noir directement dans le bitmap `PLGC` 2 bpp avec la valeur de pixel **`1`** en voisinage 8-connexe autour du blanc **`2`**. `tools/french_font.py` génère ce contour pour les 36 glyphes français dans les trois NFTR.

## Reconstruire et vérifier

Python 3.11 ou ultérieur ; outils Python utilisant la bibliothèque standard. Fournir localement les bases JP et EN v1.07 pour les vérifications du catalogue.

```powershell
python tools/build_localization.py jp.nds translations/alpha-130.json fr-reconstruit.nds
```

[Récapitulatif Alpha 130](docs/ALPHA_130.md) · [Récapitulatif Alpha 121](docs/ALPHA_121.md) · [Manifeste](translations/alpha-130.json) · [Progression](docs/TRANSLATION_PROGRESS.md) · [Glossaire](glossary/GLOSSARY.md)

Contrôles automatiques réussis (0 caractère japonais, 0 fuite anglaise, 0 double espace, 0 balise de nom collée, 0 ligne > 195 px, 3 NFTR avec contour `1` intact, patch `xdelta3` réappliqué octet par octet). **Confirmation visuelle finale dans MelonDS recommandée** pour la scène `123d4215` et l’introduction. Archives publiques sans ROM ni sauvegarde.
