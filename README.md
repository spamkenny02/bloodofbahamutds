# Blood of Bahamut FR · Alpha 10

Projet de localisation française pour Nintendo DS. Alpha 10 contient 63 entrées cumulées, soit 45 champs DTX et 18 champs événementiels. Elle complète le tutoriel de combat et limite les dialogues modifiés à quatre lignes. Le rendu des nouveaux champs reste à vérifier en jeu.

## Appliquer le patch

Décompresser l’image japonaise de 64 Mio, **CYJJ, révision 00**, CRC32 **1306A2ED**, puis utiliser xdelta3. Les commandes ci-dessous partent de la racine du dossier.

```powershell
xdelta3 -d -s jp.nds patches/bahamut-fr-alpha-10.xdelta build/fr-alpha-10.nds
Get-FileHash -Algorithm SHA256 build/fr-alpha-10.nds
```

- SHA-256 JP attendu `9346f91a85eee01ea10e4ca807c69740b82f378692da273f27895c06ae750319`
- CRC32 FR attendu `8D82DEC2`
- SHA-256 FR attendu `267b98dea6b1889a7ee044d3a9ae9ca6626a25c4d133018403f6dadbd23e081a`

Ouvrir la ROM de test et lancer **NEW GAME**, puis confirmer les noms par défaut. Les invites et la première réplique en français sont observées dans melonDS pour Alpha 05. Les nouveaux libellés UI Alpha 06 ont passé les contrôles structurels, mais leurs écrans restent à parcourir.

## Extraire et reconstruire

Python 3.11 ou ultérieur. Les outils Python utilisent la bibliothèque standard. Ils acceptent aussi les ZIP JP et EN v1.07, sauf xdelta3 utilisé directement, qui attend une image NDS décompressée.

```powershell
python tools/bahamut.py survey jp.nds en.nds extracted/local
python tools/build_localization.py jp.nds translations/alpha-10.json build/fr-reconstruit.nds
python tests/check_alpha10.py jp.nds build/fr-reconstruit.nds
python tools/build_patch.py jp.nds build/fr-reconstruit.nds patches/fr-reconstruit.xdelta
```

`build_patch.py` accepte `--xdelta` pour indiquer le chemin de l’exécutable xdelta3. L’option `extract` de `bahamut.py` extrait individuellement les fichiers NitroFS. Les catalogues complets sont générés avec les images locales.

[Manifeste Alpha 10](translations/alpha-10.json) · [Rapport Alpha 10](docs/ALPHA_10.md) · [Rapports précédents](docs/ALPHA_08.md) · [Feuille de route](ROADMAP.md)
