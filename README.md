# Blood of Bahamut FR · Alpha 11

Projet de localisation française pour Nintendo DS. Alpha 11 conserve les 63 entrées précédentes et ajoute 15 textes de saisie, de confirmations et de gestion du groupe. Le manifeste compte 60 champs DTX et 18 champs événementiels. Les contrôles automatiques passent ; les essais en émulateur seront effectués par le mainteneur.

## Appliquer le patch

Décompresser l’image japonaise de 64 Mio, **CYJJ, révision 00**, CRC32 **1306A2ED**, puis utiliser xdelta3. Les commandes ci-dessous partent de la racine du dossier.

```powershell
xdelta3 -d -s jp.nds patches/bahamut-fr-alpha-11.xdelta build/fr-alpha-11.nds
Get-FileHash -Algorithm SHA256 build/fr-alpha-11.nds
```

- SHA-256 JP attendu `9346f91a85eee01ea10e4ca807c69740b82f378692da273f27895c06ae750319`
- CRC32 FR attendu `DDA9E3B3`
- SHA-256 FR attendu `5f8c0123733f2f665062781b7514b3df0dc7157a1c148d7a17c840878ed4a856`

Ouvrir la ROM de test et lancer **NEW GAME**, puis confirmer les noms par défaut. Les invites et la première réplique en français sont observées dans melonDS pour Alpha 05. Les nouveaux écrans restent à parcourir. Voir la fiche de tests manuels Alpha 11 dans docs/TEST_MANUEL_ALPHA_11.md.

## Extraire et reconstruire

Python 3.11 ou ultérieur. Les outils Python utilisent la bibliothèque standard. Ils acceptent aussi les ZIP JP et EN v1.07, sauf xdelta3 utilisé directement, qui attend une image NDS décompressée.

```powershell
python tools/bahamut.py survey jp.nds en.nds extracted/local
python tools/build_localization.py jp.nds translations/alpha-11.json build/fr-reconstruit.nds
python tests/check_alpha11.py jp.nds build/fr-reconstruit.nds
python tools/build_patch.py jp.nds build/fr-reconstruit.nds patches/fr-reconstruit.xdelta
```

`build_patch.py` accepte `--xdelta` pour indiquer le chemin de l’exécutable xdelta3. L’option `extract` de `bahamut.py` extrait individuellement les fichiers NitroFS. Les catalogues complets sont générés avec les images locales.

[Manifeste Alpha 11](translations/alpha-11.json) · [Rapport Alpha 11](docs/ALPHA_11.md) · [Rapports précédents](docs/ALPHA_08.md) · [Feuille de route](ROADMAP.md)
