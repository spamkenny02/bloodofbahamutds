# Blood of Bahamut FR · Alpha 117

Projet de localisation française pour Nintendo DS. **Version provisoire à relire** : 4441 entrées renseignées en français, dont 1678 brouillons ajoutés depuis Alpha 110. Les 2 763 entrées précédentes sont conservées exactement. Les nouveaux textes ne sont pas validés en jeu et leurs hauteurs de fenêtre restent inconnues.

## Appliquer le patch

Base requise : ROM japonaise CYJJ révision 00 de 64 Mio, CRC32 `1306A2ED`, SHA-256 `9346f91a85eee01ea10e4ca807c69740b82f378692da273f27895c06ae750319`. Le patch s’applique à cette base japonaise.

```powershell
xdelta3 -d -s jp.nds patches/bahamut-fr-alpha-117.xdelta fr-alpha-117.nds
Get-FileHash -Algorithm SHA256 fr-alpha-117.nds
```

Résultat attendu : CRC32 `974DAC44`, SHA-256 `4389c5e88d7456637cc25ef952720486aecb22c3a6227f15168f8f00fb635b46`.

## Reconstruire et vérifier

Python 3.11 ou ultérieur ; outils Python utilisant la bibliothèque standard. Fournir localement les images JP et EN v1.07 pour les contrôles du catalogue.

```powershell
python tools/build_localization.py jp.nds translations/alpha-117.json fr-reconstruit.nds
python tests/check_release.py 117 jp.nds fr-reconstruit.nds
python tests/check_workspace.py jp.nds en.nds fr-reconstruit.nds 117
```

[Manifeste Alpha 117](translations/alpha-117.json) · [Rapport Alpha 117](docs/ALPHA_117.md) · [État de progression](docs/TRANSLATION_PROGRESS.md) · [Tests manuels](docs/TEST_MANUEL_ALPHA_111_120.md) · [Traduction en lot](docs/TRADUCTION_EN_LOT.md)

Les contrôles automatiques vérifient les données et la reconstruction ; aucun test en émulateur de ces versions n’a été effectué. Les observations d’Alpha 05 ne valident pas ce build. Les archives publiques ne contiennent aucune ROM ni sauvegarde.
