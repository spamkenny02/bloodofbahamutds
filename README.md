# Blood of Bahamut FR · Alpha 08

Projet de localisation française pour Nintendo DS. L’Alpha 08 conserve les 46 entrées précédentes et ajoute cinq répliques d’introduction. Quatre lignes ont une limite vérifiée de 200 pixels. Un marqueur de dialogue dynamique reste non mesurable et est signalé dans le rapport.

## Appliquer le patch

Décompresser l’image japonaise de 64 Mio, **CYJJ, révision 00**, CRC32 **1306A2ED**, puis utiliser xdelta3. Les commandes ci-dessous partent de la racine du dossier.

```powershell
xdelta3 -d -s jp.nds patches/bahamut-fr-alpha-08.xdelta build/fr-alpha-08.nds
Get-FileHash -Algorithm SHA256 build/fr-alpha-08.nds
```

- SHA-256 JP attendu `9346f91a85eee01ea10e4ca807c69740b82f378692da273f27895c06ae750319`
- CRC32 FR attendu `DE1EA19A`
- SHA-256 FR attendu `643d3f579852a9b0bb44e7759e1b8a69b80fa64fc8d702dead6bbb9678b424a6`

Ouvrir la ROM de test et lancer **NEW GAME**, puis confirmer les noms par défaut. Les invites et la première réplique en français sont observées dans melonDS pour Alpha 05. Les nouveaux libellés UI Alpha 06 ont passé les contrôles structurels, mais leurs écrans restent à parcourir.

## Extraire et reconstruire

Python 3.11 ou ultérieur. Les outils Python utilisent la bibliothèque standard. Ils acceptent aussi les ZIP JP et EN v1.07, sauf xdelta3 utilisé directement, qui attend une image NDS décompressée.

```powershell
python tools/bahamut.py survey jp.nds en.nds extracted/local
python tools/build_localization.py jp.nds translations/alpha-08.json build/fr-reconstruit.nds
python tests/check_alpha08.py jp.nds build/fr-reconstruit.nds
python tools/build_patch.py jp.nds build/fr-reconstruit.nds patches/fr-reconstruit.xdelta
```

`build_patch.py` accepte `--xdelta` pour indiquer le chemin de l’exécutable xdelta3. L’option `extract` de `bahamut.py` extrait individuellement les fichiers NitroFS. Les catalogues complets sont générés avec les images locales.

[Manifeste Alpha 08](translations/alpha-08.json) · [Rapport Alpha 08](docs/ALPHA_08.md) · [Rapports précédents](docs/ALPHA_07.md) · [Feuille de route](ROADMAP.md)
