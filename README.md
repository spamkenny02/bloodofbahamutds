# Blood of Bahamut FR · Alpha 121

Version expérimentale française : **192 crédits relus**, dont 188 entrées conservées et quatre mentions traduites ; **164 champs d’objets relus** et corrections ciblées des brouillons. Le catalogue contient 5 164 entrées FR. Les autres brouillons, les images et le rendu en jeu restent à vérifier.

## Appliquer le patch

[Télécharger le dernier patch — Alpha 121](patches/bahamut-fr-alpha-121.xdelta), **sans compression secondaire LZMA**. Le dossier `patches/` conserve uniquement cette version ; les anciennes restent accessibles dans les tags historiques.

Utiliser la ROM japonaise CYJJ révision 00 de 64 Mio, CRC32 `1306A2ED`, SHA-256 `9346f91a85eee01ea10e4ca807c69740b82f378692da273f27895c06ae750319`.

```powershell
xdelta3 -d -s jp.nds patches/bahamut-fr-alpha-121.xdelta fr-alpha-121.nds
Get-FileHash -Algorithm SHA256 fr-alpha-121.nds
```

Résultat attendu : CRC32 `72037C81`, SHA-256 `1508a54d2daac3843edb8f71d80ea53d7389bfa53d38f94fb39df81b4a98ca6f`.

## Reconstruire et vérifier

Python 3.11 ou ultérieur ; outils Python utilisant la bibliothèque standard. Fournir localement les bases JP et EN v1.07 pour les vérifications du catalogue.

```powershell
python tools/build_localization.py jp.nds translations/alpha-121.json fr-reconstruit.nds
python tests/check_release.py 121 jp.nds fr-reconstruit.nds
python tests/check_alpha121_review.py jp.nds en.nds fr-reconstruit.nds
python tests/check_workspace.py jp.nds en.nds fr-reconstruit.nds 121
```

[Récapitulatif et limites](docs/ALPHA_121.md) · [Relecture des crédits](docs/CREDITS_RELECTURE_ALPHA_121.md) · [Manifeste](translations/alpha-121.json) · [Progression](docs/TRANSLATION_PROGRESS.md) · [Traduction en lot](docs/TRADUCTION_EN_LOT.md)

Contrôles automatiques réussis, **aucun essai en émulateur pour ce build**. Les observations d’Alpha 05 ne valident pas cette version. Archives publiques sans ROM ni sauvegarde.
