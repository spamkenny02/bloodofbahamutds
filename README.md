# Blood of Bahamut FR · Alpha 30

Projet de localisation française pour Nintendo DS. Alpha 30 ajoute 14 textes pour crédits de communication et catalogue unifié. Le manifeste cumulatif compte 264 champs DTX, 18 champs événementiels et 67 champs de crédits, soit 349 entrées. Contrôles automatiques vérifiés, essais en émulateur à effectuer par le mainteneur.

## Appliquer le patch

Décompresser l’image japonaise de 64 Mio, **CYJJ, révision 00**, CRC32 **1306A2ED**, puis utiliser xdelta3. Les commandes ci-dessous partent de la racine du dossier.

```powershell
xdelta3 -d -s jp.nds patches/bahamut-fr-alpha-30.xdelta build/fr-alpha-30.nds
Get-FileHash -Algorithm SHA256 build/fr-alpha-30.nds
```

- SHA-256 JP attendu `9346f91a85eee01ea10e4ca807c69740b82f378692da273f27895c06ae750319`
- CRC32 FR attendu `A8DD0E8D`
- SHA-256 FR attendu `d6d2a21af8a97238a0a9a704efa8324e848a9bd12206186072e5670322ffd5d8`

Ouvrir la ROM de test et lancer **NEW GAME**, puis confirmer les noms par défaut. Les invites et la première réplique en français sont observées dans melonDS pour Alpha 05. Les nouveaux écrans restent à parcourir. Voir la fiche de tests manuels Alpha 30 dans docs/TEST_MANUEL_ALPHA_21_30.md.

## Extraire et reconstruire

Python 3.11 ou ultérieur. Les outils Python utilisent la bibliothèque standard. Ils acceptent aussi les ZIP JP et EN v1.07, sauf xdelta3 utilisé directement, qui attend une image NDS décompressée.

```powershell
python tools/bahamut.py survey jp.nds en.nds extracted/local
python tools/build_localization.py jp.nds translations/alpha-30.json build/fr-reconstruit.nds
python tests/check_release.py 30 jp.nds build/fr-reconstruit.nds
python tools/build_patch.py jp.nds build/fr-reconstruit.nds patches/fr-reconstruit.xdelta
```

`build_patch.py` accepte `--xdelta` pour indiquer le chemin de l’exécutable xdelta3. L’option `extract` de `bahamut.py` extrait individuellement les fichiers NitroFS. Les catalogues complets sont générés avec les images locales.

[Manifeste Alpha 30](translations/alpha-30.json) · [Rapport Alpha 30](docs/ALPHA_30.md) · [Rapports précédents](docs/ALPHA_08.md) · [Feuille de route](ROADMAP.md)

[Traduction en un lot et audit de couverture](docs/TRADUCTION_EN_LOT.md)
