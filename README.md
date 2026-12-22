# Blood of Bahamut FR · Alpha 09

Projet de localisation française pour Nintendo DS. L’Alpha 09 ajoute six textes de tutoriel sur le déplacement et l’attaque au manifeste cumulatif. Les quatre consignes ont une largeur limitée à 200 pixels. Leur validation visuelle reste à faire.

## Appliquer le patch

Décompresser l’image japonaise de 64 Mio, **CYJJ, révision 00**, CRC32 **1306A2ED**, puis utiliser xdelta3. Les commandes ci-dessous partent de la racine du dossier.

```powershell
xdelta3 -d -s jp.nds patches/bahamut-fr-alpha-09.xdelta build/fr-alpha-09.nds
Get-FileHash -Algorithm SHA256 build/fr-alpha-09.nds
```

- SHA-256 JP attendu `9346f91a85eee01ea10e4ca807c69740b82f378692da273f27895c06ae750319`
- CRC32 FR attendu `D889114E`
- SHA-256 FR attendu `9c9a5a55aa1f3e24c117a8bc0b47de7ba706c412f74a7c14ae32891c92f7e36f`

Ouvrir la ROM de test et lancer **NEW GAME**, puis confirmer les noms par défaut. Les invites et la première réplique en français sont observées dans melonDS pour Alpha 05. Les nouveaux libellés UI Alpha 06 ont passé les contrôles structurels, mais leurs écrans restent à parcourir.

## Extraire et reconstruire

Python 3.11 ou ultérieur. Les outils Python utilisent la bibliothèque standard. Ils acceptent aussi les ZIP JP et EN v1.07, sauf xdelta3 utilisé directement, qui attend une image NDS décompressée.

```powershell
python tools/bahamut.py survey jp.nds en.nds extracted/local
python tools/build_localization.py jp.nds translations/alpha-09.json build/fr-reconstruit.nds
python tests/check_alpha09.py jp.nds build/fr-reconstruit.nds
python tools/build_patch.py jp.nds build/fr-reconstruit.nds patches/fr-reconstruit.xdelta
```

`build_patch.py` accepte `--xdelta` pour indiquer le chemin de l’exécutable xdelta3. L’option `extract` de `bahamut.py` extrait individuellement les fichiers NitroFS. Les catalogues complets sont générés avec les images locales.

[Manifeste Alpha 09](translations/alpha-09.json) · [Rapport Alpha 09](docs/ALPHA_09.md) · [Rapports précédents](docs/ALPHA_08.md) · [Feuille de route](ROADMAP.md)
