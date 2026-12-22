# Blood of Bahamut FR · Alpha 04

Projet de localisation française pour Nintendo DS. L’Alpha 04 réinsère des textes de menus et de dialogues depuis un manifeste JSON. Le patch de test traduit la première invite de saisie du nom et une réplique de l’introduction. Les deux textes ont été vérifiés dans melonDS 1.1.

## Appliquer le patch

Décompresser l’image japonaise de 64 Mio, **CYJJ, révision 00**, CRC32 **1306A2ED**, puis utiliser xdelta3. Les commandes ci-dessous partent de la racine du dossier.

```powershell
xdelta3 -d -s jp.nds patches/bahamut-fr-alpha-04.xdelta build/fr-alpha-04.nds
Get-FileHash -Algorithm SHA256 build/fr-alpha-04.nds
```

- SHA-256 JP attendu `9346f91a85eee01ea10e4ca807c69740b82f378692da273f27895c06ae750319`
- SHA-256 FR attendu `b209757e64efa4f6f7aba0bb09ec70c660945c0d36cc82a7ab0d919fdf95782e`

Ouvrir la ROM de test et lancer **NEW GAME**, puis confirmer les noms par défaut. Le texte français apparaît dans l’invite de nom du joueur, puis dans l’introduction. Toucher l’indicateur de suite pour lire la réplique japonaise suivante.

## Extraire et reconstruire

Python 3.11 ou ultérieur. Les outils Python utilisent la bibliothèque standard. Ils acceptent aussi les ZIP JP et EN v1.07, sauf xdelta3 utilisé directement, qui attend une image NDS décompressée.

```powershell
python tools/bahamut.py survey jp.nds en.nds extracted/local
python tools/build_localization.py jp.nds translations/alpha-04.json build/fr-reconstruit.nds
python tests/check_alpha04.py jp.nds build/fr-reconstruit.nds
python tools/build_patch.py jp.nds build/fr-reconstruit.nds build/fr-alpha-04.xdelta
```

`build_patch.py` accepte `--xdelta` pour indiquer le chemin de l’exécutable xdelta3. L’option `extract` de `bahamut.py` extrait individuellement les fichiers NitroFS. Les catalogues complets sont générés avec les images locales.

[Manifeste, limites et résultats](docs/ALPHA_04.md) · [Formats des événements](docs/EVENT_TEXT.md) · [Feuille de route](ROADMAP.md)
