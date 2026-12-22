# Blood of Bahamut FR · Alpha 07

Projet de localisation française pour Nintendo DS. L’Alpha 07 conserve les 26 entrées précédentes et ajoute 20 textes au parcours de mission. Les 36 caractères français restent pris en charge dans les trois polices. Les largeurs sont calculées ; les nouveaux écrans restent à vérifier en jeu.

## Appliquer le patch

Décompresser l’image japonaise de 64 Mio, **CYJJ, révision 00**, CRC32 **1306A2ED**, puis utiliser xdelta3. Les commandes ci-dessous partent de la racine du dossier.

```powershell
xdelta3 -d -s jp.nds patches/bahamut-fr-alpha-07.xdelta build/fr-alpha-07.nds
Get-FileHash -Algorithm SHA256 build/fr-alpha-07.nds
```

- SHA-256 JP attendu `9346f91a85eee01ea10e4ca807c69740b82f378692da273f27895c06ae750319`
- CRC32 FR attendu `615A7028`
- SHA-256 FR attendu `3151e810da754419ca773576a517529f4e4e1709880de02af2c7d80770bfdae2`

Ouvrir la ROM de test et lancer **NEW GAME**, puis confirmer les noms par défaut. Les invites et la première réplique en français sont observées dans melonDS pour Alpha 05. Les nouveaux libellés UI Alpha 06 ont passé les contrôles structurels, mais leurs écrans restent à parcourir.

## Extraire et reconstruire

Python 3.11 ou ultérieur. Les outils Python utilisent la bibliothèque standard. Ils acceptent aussi les ZIP JP et EN v1.07, sauf xdelta3 utilisé directement, qui attend une image NDS décompressée.

```powershell
python tools/bahamut.py survey jp.nds en.nds extracted/local
python tools/build_localization.py jp.nds translations/alpha-07.json build/fr-reconstruit.nds
python tests/check_alpha07.py jp.nds build/fr-reconstruit.nds
python tools/build_patch.py jp.nds build/fr-reconstruit.nds patches/fr-reconstruit.xdelta
```

`build_patch.py` accepte `--xdelta` pour indiquer le chemin de l’exécutable xdelta3. L’option `extract` de `bahamut.py` extrait individuellement les fichiers NitroFS. Les catalogues complets sont générés avec les images locales.

[Manifeste Alpha 07](translations/alpha-07.json) · [Rapport Alpha 07](docs/ALPHA_07.md) · [Limites d’Alpha 05](docs/ALPHA_05.md) · [Feuille de route](ROADMAP.md)
