# Blood of Bahamut FR · Alpha 03

Prototype technique pour la cartouche japonaise CYJJ, révision 00, CRC32 **1306A2ED**. Le patch affiche un dialogue expérimental en français sur l’écran de saisie du nom. Le démarrage et le rendu de **É**, **à** et **é** ont été observés dans melonDS 1.1.

L’Alpha 02 extrait 4 364 slots DTX et 2 490 champs événementiels alignés JP/EN. Voir le [rapport événementiel](docs/EVENT_TEXT.md).

**Pour tester l’introduction française**, appliquer le patch Alpha 03 en suivant le [rapport Alpha 03](docs/ALPHA_03.md). Les lignes de commande historiques Alpha 01 figurent ci-dessous.

## Appliquer le patch Alpha 01

Décompresser l’archive japonaise et vérifier le SHA-256 du fichier NDS. La sortie attendue pèse 67 108 864 octets.

```powershell
Get-FileHash -Algorithm SHA256 jp.nds
xdelta3 -d -s jp.nds patches/bahamut-fr-alpha-01.xdelta build/fr-alpha-01.nds
Get-FileHash -Algorithm SHA256 build/fr-alpha-01.nds
```

- Entrée JP attendue `9346f91a85eee01ea10e4ca807c69740b82f378692da273f27895c06ae750319`
- Sortie FR attendue `01a6ce60d319982bb30f70050f8403be2979484cf140d8ed08e4818f0adaa9ee`

Dans melonDS, ouvrir la sortie puis toucher **NEW GAME** sur l’écran inférieur. Employer une sortie et une sauvegarde de test distinctes.

## Reproduire l’analyse et la reconstruction

Les outils Python utilisent la bibliothèque standard. Python 3.11 ou ultérieur est requis pour lancer aussi la vérification. Les commandes acceptent directement les ZIP d’origine à la place des deux fichiers NDS. L’extraction crée un nouveau répertoire et la construction refuse d’écraser sa sortie.

```powershell
python tools/bahamut.py survey jp.nds en.nds extracted/local
python tools/bahamut.py extract jp.nds extracted/nitrofs-jp
python tools/bahamut.py build-test jp.nds translations/essai.txt build/fr-reconstruit.nds
python tests/check.py jp.nds en.nds build/fr-reconstruit.nds
xdelta3 -e -A -B 67108864 -s jp.nds build/fr-reconstruit.nds build/fr-alpha-01.xdelta
```

Les catalogues DTX, événements et crédits sont générés localement, avec les références script–texte et l’inventaire graphique. Le dépôt contient les outils, les rapports de cartographie et le patch de test. Les ROM et les exports de contenu restent dans l’espace de travail local.

[Rapport technique](docs/TECHNICAL_DOCUMENTATION.md) · [Validation](docs/TEST_REPORT.md) · [Feuille de route](ROADMAP.md)
