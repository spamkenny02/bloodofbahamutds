# Alpha 05 · Caractères français

Les 36 caractères demandés sont ajoutés aux trois NFTR de `data/font.dpk`. Les bitmaps, métriques et correspondances des glyphes d’origine sont préservés. Les dessins ajoutés sont définis dans `tools/french_font.py`.

```text
à â ä æ ç é è ê ë î ï ô ö œ ù û ü ÿ
À Â Ä Æ Ç É È Ê Ë Î Ï Ô Ö Œ Ù Û Ü Ÿ
```

## Manifeste et largeurs

Le champ racine `font` accepte `fr-complete` pour les 36 caractères ou `fr-legacy` pour le profil historique É, à, é. Le profil historique reste la valeur par défaut et reproduit les anciens essais. Les polices sont étendues lorsqu’une édition utilise un caractère ajouté.

Chaque édition peut préciser `nftr` (identifiant 1, 2 ou 3, par défaut 1) et `limite_px` (entier positif). L’identifiant sélectionne la police pour le calcul de largeur, sans changer la police choisie par le jeu. Le constructeur lit les métriques NFTR et refuse une ligne dépassant la limite. Une expansion de contrôle non mesurable produit une largeur inconnue et est refusée si une limite est imposée. Les textes sont normalisés en NFC et les espaces insécables deviennent des espaces compatibles avec le moteur.

Les limites 195 et 200 px du manifeste sont des seuils prudents pour cet essai. Elles ne constituent pas une mesure des dimensions maximales de toutes les fenêtres du jeu.

| Texte | Largeurs calculées par ligne, en pixels | Limite | Observation melonDS 1.1 |
| --- | --- | ---: | --- |
| Invite du nom du joueur | 111, 157, 94, 109 | 195 | Quatre lignes lisibles, dont le î de reconnaître. |
| Invite du nom du héros | 141, 147, 158 | 195 | Trois lignes lisibles. |
| Première réplique de l’introduction | 131, 107 | 200 | Deux lignes françaises affichées après confirmation des noms. |
| Panneau de diagnostic des 36 lettres | 123, 123, 123, 123 | 155 | Les quatre lignes apparaissent dans la saisie et l’introduction. |

Le panneau est reproductible avec `translations/glyphes-alpha-05.json`. Il remplace temporairement les deux textes d’essai et ne fait pas partie du patch distribué. La réplique japonaise suivante a également été observée sur cette ROM de diagnostic.

## Vérifications

Les tests Alpha 01 à 05 passent. Ils couvrent les anciens builds, les 36 codes distincts et non attribués en CP932, leur absence dans les textes JP DTX, événements et crédits analysés, les bitmaps non vides et distincts, ainsi que la conservation des anciens bitmaps, métriques et CMAP dans les trois polices. La reconstruction est déterministe. Les caractères non pris en charge, les contrôles altérés et les dépassements de largeur sont refusés.

Les 36 lettres ont été observées avec la police principale. Les polices 2 et 3 sont vérifiées structurellement, mais leur affichage dans leurs usages réels reste à tester. Les combats, sauvegardes internes, chargements, DeSmuME, matériel et multijoueur restent à tester.

| Ressource | Taille JP | Taille Alpha 05 |
| --- | ---: | ---: |
| `data/text/txt_menu.dtx` | 10 038 | 10 340 |
| `data/font.dpk` | 82 944 | 87 856 |
| `data/event/event_txt.dpk` | 230 784 | 230 848 |

## Empreintes

Le patch xdelta3 a été décodé et sa sortie comparée à la reconstruction. L’image issue du patch a été lancée dans melonDS pour les trois textes français.

- Base JP, CRC32 `1306A2ED`, SHA-256 `9346f91a85eee01ea10e4ca807c69740b82f378692da273f27895c06ae750319`.
- ROM Alpha 05, CRC32 `A55AD900`, SHA-256 `b96ced4734b708f71b26244fbb5dad9ac5dc757d0a814436cd9b0631bfb094dd`.
- Patch de 3 815 octets, SHA-256 `7c8bb5434a31ae509b337f0fb92f3e3ab8cf24abdc18ac26158fa00d07783052`.
- ROM de diagnostic, CRC32 `F3551D87`, SHA-256 `7b1342a4ac2247744caf061478aec48cb7f70efeeb2553080762a7e4e1ede3fb`.

Le détail caractère/code/index/avance pour les trois polices figure dans [le rapport des glyphes](../reports/font-glyphs-alpha-05.json).
