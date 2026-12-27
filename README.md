# Blood of Bahamut FR · Alpha 46

Projet de localisation française pour Nintendo DS. Alpha 46 ajoute 36 textes pour titres honorifiques i. Le manifeste cumulatif compte 1127 champs DTX, 39 champs événementiels et 76 champs de crédits, soit 1242 entrées. Contrôles automatiques vérifiés, essais en émulateur à effectuer par le mainteneur.

## Appliquer le patch

Décompresser l’image japonaise de 64 Mio, **CYJJ, révision 00**, CRC32 **1306A2ED**, puis utiliser xdelta3. Les commandes ci-dessous partent de la racine du dossier.

```powershell
xdelta3 -d -s jp.nds patches/bahamut-fr-alpha-46.xdelta build/fr-alpha-46.nds
Get-FileHash -Algorithm SHA256 build/fr-alpha-46.nds
```

- SHA-256 JP attendu `9346f91a85eee01ea10e4ca807c69740b82f378692da273f27895c06ae750319`
- CRC32 FR attendu `9082C595`
- SHA-256 FR attendu `390fb71d0dc7f2787dfc9ca572cbea138b2d4cbc713865a1d70aa29f25505ea7`

Ouvrir la ROM de test et lancer **NEW GAME**, puis confirmer les noms par défaut. Les invites et la première réplique en français sont observées dans melonDS pour Alpha 05. Les nouveaux écrans restent à parcourir. Voir la fiche de tests manuels Alpha 46 dans docs/TEST_MANUEL_ALPHA_31_40.md.

## Extraire et reconstruire

Python 3.11 ou ultérieur. Les outils Python utilisent la bibliothèque standard. Ils acceptent aussi les ZIP JP et EN v1.07, sauf xdelta3 utilisé directement, qui attend une image NDS décompressée.

```powershell
python tools/bahamut.py survey jp.nds en.nds extracted/local
python tools/build_localization.py jp.nds translations/alpha-46.json build/fr-reconstruit.nds
python tests/check_release.py 46 jp.nds build/fr-reconstruit.nds
python tools/build_patch.py jp.nds build/fr-reconstruit.nds patches/fr-reconstruit.xdelta
```

`build_patch.py` accepte `--xdelta` pour indiquer le chemin de l’exécutable xdelta3. L’option `extract` de `bahamut.py` extrait individuellement les fichiers NitroFS. Les catalogues complets sont générés avec les images locales.

[Manifeste Alpha 46](translations/alpha-46.json) · [Rapport Alpha 46](docs/ALPHA_46.md) · [Rapports précédents](docs/ALPHA_08.md) · [Feuille de route](ROADMAP.md)

[Traduction en un lot et audit de couverture](docs/TRADUCTION_EN_LOT.md)

Le lot Alpha 31–40 ajoute 593 traductions. Le corpus entier n’est pas terminé : 4 218 entrées restent à traduire, plus 192 champs de crédits à revoir. Les contrôles et le clavier japonais conservés ne sont pas comptés comme traductions.
