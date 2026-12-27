# Blood of Bahamut FR · Alpha 86

Projet de localisation française pour Nintendo DS. Alpha 86 ajoute 8 textes pour élixirs de butin et de rareté. Le manifeste cumulatif compte 2130 champs DTX, 39 champs événementiels et 76 champs de crédits, soit 2245 entrées. Contrôles automatiques vérifiés, essais en émulateur à effectuer par le mainteneur.

## Appliquer le patch

Décompresser l’image japonaise de 64 Mio, **CYJJ, révision 00**, CRC32 **1306A2ED**, puis utiliser xdelta3. Les commandes ci-dessous partent de la racine du dossier.

```powershell
xdelta3 -d -s jp.nds patches/bahamut-fr-alpha-86.xdelta build/fr-alpha-86.nds
Get-FileHash -Algorithm SHA256 build/fr-alpha-86.nds
```

- SHA-256 JP attendu `9346f91a85eee01ea10e4ca807c69740b82f378692da273f27895c06ae750319`
- CRC32 FR attendu `04F84259`
- SHA-256 FR attendu `35774d4b114c6d22180d11b3732df5a20dec292355d2f234a8e6e8653342a3a5`

Ouvrir la ROM de test et lancer **NEW GAME**, puis confirmer les noms par défaut. Les invites et la première réplique en français sont observées dans melonDS pour Alpha 05. Les nouveaux écrans restent à parcourir. Voir la [fiche de tests manuels Alpha 81–100](docs/TEST_MANUEL_ALPHA_81_100.md).

## Extraire et reconstruire

Python 3.11 ou ultérieur. Les outils Python utilisent la bibliothèque standard. Ils acceptent aussi les ZIP JP et EN v1.07, sauf xdelta3 utilisé directement, qui attend une image NDS décompressée.

```powershell
python tools/bahamut.py survey jp.nds en.nds extracted/local
python tools/build_localization.py jp.nds translations/alpha-86.json build/fr-reconstruit.nds
python tests/check_release.py 86 jp.nds build/fr-reconstruit.nds
python tools/build_patch.py jp.nds build/fr-reconstruit.nds patches/fr-reconstruit.xdelta
```

`build_patch.py` accepte `--xdelta` pour indiquer le chemin de l’exécutable xdelta3. L’option `extract` de `bahamut.py` extrait individuellement les fichiers NitroFS. Les catalogues complets sont générés avec les images locales.

[Manifeste Alpha 86](translations/alpha-86.json) · [Rapport Alpha 86](docs/ALPHA_86.md) · [Rapports précédents](docs/ALPHA_08.md) · [Feuille de route](ROADMAP.md)

[Traduction en un lot et audit de couverture](docs/TRADUCTION_EN_LOT.md)

Le lot Alpha 31–40 ajoute 593 traductions. À ce jalon, 4 218 entrées restaient à traduire, plus 192 champs de crédits à revoir. Les contrôles et le clavier japonais conservés ne sont pas comptés comme traductions.

Alpha 41–50 ajoute 418 traductions : 162 titres de missions, 102 champs de grandes épées, 70 champs de titres honorifiques, 64 intitulés du guide et 20 résumés de missions. Le corpus reste partiel.

Alpha 51–60 ajoute 249 traductions : 21 résumés de l’histoire principale, 156 champs d’armes, 40 champs de titres honorifiques et 32 textes d’aide. Le corpus reste partiel.

Alpha 61–65 ajoute 102 traductions et porte le total à 1 711. Restent 3 449 entrées à traduire et 192 crédits à revoir. Les 835 champs vides, 725 contrôles seuls et 730 cellules du clavier japonais conservées ne sont pas comptés comme traduits. Les nouvelles pages d’aide utilisent au maximum six lignes, selon les sources ; leur rendu reste à vérifier en jeu.

Alpha 66–70 porte le total à 1 871 traductions. Restent 3 289 entrées à traduire et 192 crédits à revoir. Les champs vides, contrôles seuls et cellules du clavier japonais conservées ne sont pas comptés comme traduits.

Alpha 71–80 porte le total à 2 159 traductions. Restent 3 001 entrées à traduire et 192 crédits à revoir.
