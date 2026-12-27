# Blood of Bahamut FR · Alpha 23

Projet de localisation française pour Nintendo DS. Alpha 23 ajoute 12 textes pour types de combat. Le manifeste cumulatif compte 243 champs DTX, 18 champs événementiels et 0 champs de crédits, et 0 rubriques de crédits, soit 261 entrées. Contrôles automatiques vérifiés, essais en émulateur à effectuer par le mainteneur.

## Appliquer le patch

Décompresser l’image japonaise de 64 Mio, **CYJJ, révision 00**, CRC32 **1306A2ED**, puis utiliser xdelta3. Les commandes ci-dessous partent de la racine du dossier.

```powershell
xdelta3 -d -s jp.nds patches/bahamut-fr-alpha-23.xdelta build/fr-alpha-23.nds
Get-FileHash -Algorithm SHA256 build/fr-alpha-23.nds
```

- SHA-256 JP attendu `9346f91a85eee01ea10e4ca807c69740b82f378692da273f27895c06ae750319`
- CRC32 FR attendu `F37A10E2`
- SHA-256 FR attendu `75b88e1e9515572fd3ed2ed234f7b95388d762e67f20c81e4296f8f5677b4e21`

Ouvrir la ROM de test et lancer **NEW GAME**, puis confirmer les noms par défaut. Les invites et la première réplique en français sont observées dans melonDS pour Alpha 05. Les nouveaux écrans restent à parcourir. Voir la fiche de tests manuels Alpha 23 dans docs/TEST_MANUEL_ALPHA_13_20.md.

## Extraire et reconstruire

Python 3.11 ou ultérieur. Les outils Python utilisent la bibliothèque standard. Ils acceptent aussi les ZIP JP et EN v1.07, sauf xdelta3 utilisé directement, qui attend une image NDS décompressée.

```powershell
python tools/bahamut.py survey jp.nds en.nds extracted/local
python tools/build_localization.py jp.nds translations/alpha-23.json build/fr-reconstruit.nds
python tests/check_release.py 23 jp.nds build/fr-reconstruit.nds
python tools/build_patch.py jp.nds build/fr-reconstruit.nds patches/fr-reconstruit.xdelta
```

`build_patch.py` accepte `--xdelta` pour indiquer le chemin de l’exécutable xdelta3. L’option `extract` de `bahamut.py` extrait individuellement les fichiers NitroFS. Les catalogues complets sont générés avec les images locales.

[Manifeste Alpha 23](translations/alpha-23.json) · [Rapport Alpha 23](docs/ALPHA_23.md) · [Rapports précédents](docs/ALPHA_08.md) · [Feuille de route](ROADMAP.md)
