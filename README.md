# Blood of Bahamut FR · Alpha 26

Projet de localisation française pour Nintendo DS. Alpha 26 ajoute 18 textes pour crédits de création. Le manifeste cumulatif compte 264 champs DTX, 18 champs événementiels et 18 champs de crédits, et 18 rubriques de crédits, soit 300 entrées. Contrôles automatiques vérifiés, essais en émulateur à effectuer par le mainteneur.

## Appliquer le patch

Décompresser l’image japonaise de 64 Mio, **CYJJ, révision 00**, CRC32 **1306A2ED**, puis utiliser xdelta3. Les commandes ci-dessous partent de la racine du dossier.

```powershell
xdelta3 -d -s jp.nds patches/bahamut-fr-alpha-26.xdelta build/fr-alpha-26.nds
Get-FileHash -Algorithm SHA256 build/fr-alpha-26.nds
```

- SHA-256 JP attendu `9346f91a85eee01ea10e4ca807c69740b82f378692da273f27895c06ae750319`
- CRC32 FR attendu `6BD806CF`
- SHA-256 FR attendu `25fa830bf7700b992e3fc96cacf243d80cd70c26176268417aefc28ad23a6a75`

Ouvrir la ROM de test et lancer **NEW GAME**, puis confirmer les noms par défaut. Les invites et la première réplique en français sont observées dans melonDS pour Alpha 05. Les nouveaux écrans restent à parcourir. Voir la fiche de tests manuels Alpha 26 dans docs/TEST_MANUEL_ALPHA_13_20.md.

## Extraire et reconstruire

Python 3.11 ou ultérieur. Les outils Python utilisent la bibliothèque standard. Ils acceptent aussi les ZIP JP et EN v1.07, sauf xdelta3 utilisé directement, qui attend une image NDS décompressée.

```powershell
python tools/bahamut.py survey jp.nds en.nds extracted/local
python tools/build_localization.py jp.nds translations/alpha-26.json build/fr-reconstruit.nds
python tests/check_release.py 26 jp.nds build/fr-reconstruit.nds
python tools/build_patch.py jp.nds build/fr-reconstruit.nds patches/fr-reconstruit.xdelta
```

`build_patch.py` accepte `--xdelta` pour indiquer le chemin de l’exécutable xdelta3. L’option `extract` de `bahamut.py` extrait individuellement les fichiers NitroFS. Les catalogues complets sont générés avec les images locales.

[Manifeste Alpha 26](translations/alpha-26.json) · [Rapport Alpha 26](docs/ALPHA_26.md) · [Rapports précédents](docs/ALPHA_08.md) · [Feuille de route](ROADMAP.md)
