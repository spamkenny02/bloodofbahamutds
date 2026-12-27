# Blood of Bahamut FR · Alpha 128

Version expérimentale française : **192 crédits relus**, dont 188 entrées conservées et quatre mentions traduites ; **164 champs d’objets relus** et corrections ciblées des brouillons. Le catalogue contient 5 164 entrées FR. Les autres brouillons, les images et le rendu en jeu restent à vérifier.

## Appliquer le patch

[Télécharger le dernier patch — Alpha 128](patches/bahamut-fr-alpha-128.xdelta), **sans compression secondaire LZMA**. Le dossier `patches/` conserve uniquement cette version ; les anciennes restent accessibles dans les tags historiques.

Utiliser la ROM japonaise CYJJ révision 00 de 64 Mio, CRC32 `1306A2ED`, SHA-256 `9346f91a85eee01ea10e4ca807c69740b82f378692da273f27895c06ae750319`.

```powershell
xdelta3 -d -s jp.nds patches/bahamut-fr-alpha-123.xdelta fr-alpha-128.nds
Get-FileHash -Algorithm SHA256 fr-alpha-128.nds
```

Résultat attendu : CRC32 `7CECC012`, SHA-256 `8dd05d23beb862b773a5ffdb24b57560a0fbf6ba6b8cbaf01ffd1a555e2d0198`.

## Problème connu à vérifier

Dans Alpha 128, le texte du prologue affiche encore l’accent de **« effacés »** en blanc, sans contour noir, alors que le reste des lettres est correctement bordé. Le défaut reste visible dans MelonDS après application du patch. Les essais précédents ont épaissi le motif de l’accent puis l’ont relié au corps du glyphe, sans supprimer le point blanc.

Le problème semble donc venir du traitement du contour par le moteur DS (ou de la table NFTR effectivement utilisée par cette boîte de dialogue), et non du texte traduit lui-même. À vérifier par Antigravity : identifier le NFTR/font réellement rendu pour cette scène, comparer le glyphe `é` avec `e`, et déterminer si le contour doit être généré dans une autre couche ou si l’accent doit être intégré au bitmap de base.

## Reconstruire et vérifier

Python 3.11 ou ultérieur ; outils Python utilisant la bibliothèque standard. Fournir localement les bases JP et EN v1.07 pour les vérifications du catalogue.

```powershell
python tools/build_localization.py jp.nds translations/alpha-128.json fr-reconstruit.nds
python tests/check_release.py 121 jp.nds fr-reconstruit.nds
python tests/check_alpha121_review.py jp.nds en.nds fr-reconstruit.nds
python tests/check_workspace.py jp.nds en.nds fr-reconstruit.nds 121
```

[Récapitulatif et limites](docs/ALPHA_121.md) · [Relecture des crédits](docs/CREDITS_RELECTURE_ALPHA_121.md) · [Manifeste](translations/alpha-128.json) · [Progression](docs/TRANSLATION_PROGRESS.md) · [Traduction en lot](docs/TRADUCTION_EN_LOT.md)

Contrôles automatiques réussis, **aucun essai en émulateur pour ce build**. Les observations d’Alpha 05 ne valident pas cette version. Archives publiques sans ROM ni sauvegarde.
