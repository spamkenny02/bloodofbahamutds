# Blood of Bahamut FR · Alpha 21

Projet de localisation française pour Nintendo DS. Alpha 21 ajoute 12 textes pour noms et identité. Le manifeste cumulatif compte 225 champs DTX, 18 champs événementiels et 0 champs de crédits, et 0 rubriques de crédits, soit 243 entrées. Contrôles automatiques vérifiés, essais en émulateur à effectuer par le mainteneur.

## Appliquer le patch

Décompresser l’image japonaise de 64 Mio, **CYJJ, révision 00**, CRC32 **1306A2ED**, puis utiliser xdelta3. Les commandes ci-dessous partent de la racine du dossier.

```powershell
xdelta3 -d -s jp.nds patches/bahamut-fr-alpha-21.xdelta build/fr-alpha-21.nds
Get-FileHash -Algorithm SHA256 build/fr-alpha-21.nds
```

- SHA-256 JP attendu `9346f91a85eee01ea10e4ca807c69740b82f378692da273f27895c06ae750319`
- CRC32 FR attendu `95FC7F10`
- SHA-256 FR attendu `f57fef50db76567cb2d2e8d46d7539871b2bf277eed169f73991a437f7b7a8c8`

Ouvrir la ROM de test et lancer **NEW GAME**, puis confirmer les noms par défaut. Les invites et la première réplique en français sont observées dans melonDS pour Alpha 05. Les nouveaux écrans restent à parcourir. Voir la fiche de tests manuels Alpha 21 dans docs/TEST_MANUEL_ALPHA_13_20.md.

## Extraire et reconstruire

Python 3.11 ou ultérieur. Les outils Python utilisent la bibliothèque standard. Ils acceptent aussi les ZIP JP et EN v1.07, sauf xdelta3 utilisé directement, qui attend une image NDS décompressée.

```powershell
python tools/bahamut.py survey jp.nds en.nds extracted/local
python tools/build_localization.py jp.nds translations/alpha-21.json build/fr-reconstruit.nds
python tests/check_release.py 21 jp.nds build/fr-reconstruit.nds
python tools/build_patch.py jp.nds build/fr-reconstruit.nds patches/fr-reconstruit.xdelta
```

`build_patch.py` accepte `--xdelta` pour indiquer le chemin de l’exécutable xdelta3. L’option `extract` de `bahamut.py` extrait individuellement les fichiers NitroFS. Les catalogues complets sont générés avec les images locales.

[Manifeste Alpha 21](translations/alpha-21.json) · [Rapport Alpha 21](docs/ALPHA_21.md) · [Rapports précédents](docs/ALPHA_08.md) · [Feuille de route](ROADMAP.md)
