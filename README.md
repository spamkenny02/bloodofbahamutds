# Blood of Bahamut FR · Alpha 27

Projet de localisation française pour Nintendo DS. Alpha 27 ajoute 11 textes pour crédits du récit et du son. Le manifeste cumulatif compte 264 champs DTX, 18 champs événementiels et 29 champs de crédits, et 29 rubriques de crédits, soit 311 entrées. Contrôles automatiques vérifiés, essais en émulateur à effectuer par le mainteneur.

## Appliquer le patch

Décompresser l’image japonaise de 64 Mio, **CYJJ, révision 00**, CRC32 **1306A2ED**, puis utiliser xdelta3. Les commandes ci-dessous partent de la racine du dossier.

```powershell
xdelta3 -d -s jp.nds patches/bahamut-fr-alpha-27.xdelta build/fr-alpha-27.nds
Get-FileHash -Algorithm SHA256 build/fr-alpha-27.nds
```

- SHA-256 JP attendu `9346f91a85eee01ea10e4ca807c69740b82f378692da273f27895c06ae750319`
- CRC32 FR attendu `548D2B90`
- SHA-256 FR attendu `ac890420f9518ffbadd0d8fab24273f46151b11de8f0e8cb1f30fdb04bbc1b36`

Ouvrir la ROM de test et lancer **NEW GAME**, puis confirmer les noms par défaut. Les invites et la première réplique en français sont observées dans melonDS pour Alpha 05. Les nouveaux écrans restent à parcourir. Voir la fiche de tests manuels Alpha 27 dans docs/TEST_MANUEL_ALPHA_13_20.md.

## Extraire et reconstruire

Python 3.11 ou ultérieur. Les outils Python utilisent la bibliothèque standard. Ils acceptent aussi les ZIP JP et EN v1.07, sauf xdelta3 utilisé directement, qui attend une image NDS décompressée.

```powershell
python tools/bahamut.py survey jp.nds en.nds extracted/local
python tools/build_localization.py jp.nds translations/alpha-27.json build/fr-reconstruit.nds
python tests/check_release.py 27 jp.nds build/fr-reconstruit.nds
python tools/build_patch.py jp.nds build/fr-reconstruit.nds patches/fr-reconstruit.xdelta
```

`build_patch.py` accepte `--xdelta` pour indiquer le chemin de l’exécutable xdelta3. L’option `extract` de `bahamut.py` extrait individuellement les fichiers NitroFS. Les catalogues complets sont générés avec les images locales.

[Manifeste Alpha 27](translations/alpha-27.json) · [Rapport Alpha 27](docs/ALPHA_27.md) · [Rapports précédents](docs/ALPHA_08.md) · [Feuille de route](ROADMAP.md)
