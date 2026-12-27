# Blood of Bahamut FR · Alpha 114

Projet de localisation française pour Nintendo DS. **Version provisoire à relire** : 3722 entrées renseignées en français, dont 959 brouillons ajoutés depuis Alpha 110. Les 2 763 entrées précédentes sont conservées exactement. Les nouveaux textes ne sont pas validés en jeu et leurs hauteurs de fenêtre restent inconnues.

## Appliquer le patch

Base requise : ROM japonaise CYJJ révision 00 de 64 Mio, CRC32 `1306A2ED`, SHA-256 `9346f91a85eee01ea10e4ca807c69740b82f378692da273f27895c06ae750319`. Le patch s’applique à cette base japonaise.

```powershell
xdelta3 -d -s jp.nds patches/bahamut-fr-alpha-114.xdelta fr-alpha-114.nds
Get-FileHash -Algorithm SHA256 fr-alpha-114.nds
```

Résultat attendu : CRC32 `1AA265C3`, SHA-256 `bccafed3e50aa1ae9554b196e69c7c27fd87e118e63f55790af689e10df2f761`.

## Reconstruire et vérifier

Python 3.11 ou ultérieur ; outils Python utilisant la bibliothèque standard. Fournir localement les images JP et EN v1.07 pour les contrôles du catalogue.

```powershell
python tools/build_localization.py jp.nds translations/alpha-114.json fr-reconstruit.nds
python tests/check_release.py 114 jp.nds fr-reconstruit.nds
python tests/check_workspace.py jp.nds en.nds fr-reconstruit.nds 114
```

[Manifeste Alpha 114](translations/alpha-114.json) · [Rapport Alpha 114](docs/ALPHA_114.md) · [État de progression](docs/TRANSLATION_PROGRESS.md) · [Tests manuels](docs/TEST_MANUEL_ALPHA_111_120.md) · [Traduction en lot](docs/TRADUCTION_EN_LOT.md)

Les contrôles automatiques vérifient les données et la reconstruction ; aucun test en émulateur de ces versions n’a été effectué. Les observations d’Alpha 05 ne valident pas ce build. Les archives publiques ne contiennent aucune ROM ni sauvegarde.
