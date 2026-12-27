# Rapport de tests

| Vérification | Résultat observé |
| --- | --- |
| ROM japonaise, melonDS 1.1 | Démarrage, écran titre, ouverture du dialogue japonais via NEW GAME. |
| ROM FR, essais intermédiaires | Démarrage et affichage du dialogue. Le passage au latin pleine chasse a rétabli les quatre lignes. Les premiers glyphes accentués étaient invisibles. |
| ROM FR finale, melonDS 1.1 | Écran titre, puis fenêtre de saisie sur l’écran inférieur avec É, à et les deux é visibles sur quatre lignes. L’écran supérieur affiche le décor. Aucun blocage constaté jusqu’à cette fenêtre. |
| Comparaison de la ROM produite | Deux ressources modifiées. ARM9, ARM7, tables d’overlays, données des overlays et FNT identiques. Les 1 893 bitmaps de la NFTR principale sont préservés et trois bitmaps sont ajoutés. |
| Patch xdelta3 3.0.11 | Encodage et décodage exécutés. La sortie décodée et la reconstruction Python ont le même SHA-256 que l’image observée dans melonDS. |
| Validation supplémentaire | Dialogues de combat, tutoriels, chargements, sauvegardes, DeSmuME, matériel et multijoueur en attente. |

ROM FR testée, CRC32 `73911170`, SHA-256 `01a6ce60d319982bb30f70050f8403be2979484cf140d8ed08e4818f0adaa9ee`. Patch de 774 octets, SHA-256 `6da4d575d2ead82bba0d1fe0e4f979a923d745d04cf1b6ecd96812d8247e45f9`.

[Publication officielle de melonDS 1.1](https://melonds.kuribo64.net/comments.php?id=240&last=)

## Alpha 02

Les tests de lecture et de reconstruction des tables et blocs de texte ont été exécutés sur 514 banques JP/EN. Le prototype Alpha 01 passe les contrôles de non-régression. Aucun nouveau parcours en émulation pour cette extraction en lecture seule.

## Alpha 03

Les contrôles Alpha 01 et 02 passent. La sonde Alpha 03 démarre dans melonDS 1.1, affiche l’introduction française et enchaîne sur le message japonais suivant. Le décodage xdelta3 reproduit la ROM de test octet pour octet. Voir le [rapport Alpha 03](ALPHA_03.md) pour les limites et empreintes.

## Alpha 04

Les essais automatiques Alpha 01 à 04 passent. melonDS 1.1 affiche l’invite DTX relocalisée et les deux premières répliques de l’introduction dans la même partie. La ROM sans édition reproduit la base JP. Le patch reproduit la ROM testée. Voir [ALPHA_04.md](ALPHA_04.md) pour les tailles, empreintes et limites.

## Alpha 05

Les tests Alpha 01 à 05 passent. Les 36 glyphes sont distincts et non vides dans les trois NFTR, avec conservation des anciens bitmaps, métriques et correspondances. La reconstruction et le patch décodé donnent la même image. Dans melonDS 1.1, le panneau des 36 caractères est visible dans la saisie et l’introduction avec la police principale, puis la réplique japonaise suivante apparaît. Sur la ROM issue du patch distribué, les deux invites de nom et la première réplique française sont affichées. Les polices 2 et 3 ne sont pas encore observées dans leurs usages réels. Voir [ALPHA_05.md](ALPHA_05.md) pour les empreintes, largeurs et limites.

## Alpha 06

Le manifeste cumulatif contient trois entrées conservées et 23 nouveaux libellés d’interface. Le test confirme les 23 empreintes source, les trois ressources modifiées, l’extension des trois NFTR et la reconstruction déterministe des 26 entrées. L’encodage et les largeurs sont mesurables. Le patch a été décodé et comparé à la ROM reconstruite. Les écrans des nouveaux libellés n’ont pas encore été observés en émulation. Voir [ALPHA_06.md](ALPHA_06.md).

## Alpha 07

Le test confirme les 20 nouvelles sources de mission dans le manifeste cumulatif à 46 entrées et vérifie une reconstruction déterministe. Le patch xdelta3 a été décodé et comparé à l’image produite. Les écrans ajoutés n’ont pas encore été parcourus en émulation. Voir [ALPHA_07.md](ALPHA_07.md).

## Alpha 08

Le test confirme les cinq sources JP narratives, les quatre limites de 200 px, les contrôles et la reconstruction déterministe des 51 entrées cumulées. La réplique FF12 n’est pas mesurable par les métriques seules et n’a pas reçu de limite inventée. Le patch décodé correspond au build. L’observation en melonDS des cinq nouveaux champs reste à faire. Voir [ALPHA_08.md](ALPHA_08.md).

## Alpha 09

Le contrôle Alpha 09 vérifie les six empreintes source du tutoriel et les quatre plafonds de 200 px. La reconstruction des 57 entrées est déterministe. Le patch a été décodé et comparé au build. Les nouveaux écrans restent à tester en émulation. Voir [ALPHA_09.md](ALPHA_09.md).


## Alpha 10

Les 63 champs attendus et les champs non modifiés sont vérifiés. Les dialogues de cinq lignes et limites invalides sont rejetés. Toutes les versions précédentes restent reproductibles. Le patch décodé reproduit le build. La capture melonDS ne confirme pas le rendu des nouveaux champs. Voir ALPHA_10.md.


## Alpha 11

Les 78 textes attendus et tous les champs non modifiés sont vérifiés. Les 63 entrées Alpha 10 restent identiques dans le manifeste. Les 15 sources, les limites, les références et les sections exécutables passent les contrôles. Le patch décodé reproduit le build. Aucun essai melonDS effectué, conformément à la demande du mainteneur. Voir ALPHA_11.md et TEST_MANUEL_ALPHA_11.md.


## Alpha 12

Le test compare les 94 champs attendus et les champs non modifiés. Les 78 entrées Alpha 11 restent identiques. Le build est déterministe, les limites invalides sont rejetées, les références et les sections exécutables sont préservées. Le test Alpha 11 passe également. Le patch décodé reproduit le build. Aucun test en émulateur effectué. Voir ALPHA_12.md et TEST_MANUEL_ALPHA_12.md.


## Alpha 13

114 textes attendus, tous les champs non modifiés et la conservation exacte des 94 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_13.md.


## Alpha 14

134 textes attendus, tous les champs non modifiés et la conservation exacte des 114 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_14.md.


## Alpha 15

152 textes attendus, tous les champs non modifiés et la conservation exacte des 134 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_15.md.


## Alpha 16

164 textes attendus, tous les champs non modifiés et la conservation exacte des 152 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_16.md.


## Alpha 17

179 textes attendus, tous les champs non modifiés et la conservation exacte des 164 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_17.md.


## Alpha 18

192 textes attendus, tous les champs non modifiés et la conservation exacte des 179 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_18.md.


## Alpha 19

209 textes attendus, tous les champs non modifiés et la conservation exacte des 192 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_19.md.


## Alpha 20

231 textes attendus, tous les champs non modifiés et la conservation exacte des 209 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_20.md.


## Alpha 21

243 textes attendus, tous les champs non modifiés et la conservation exacte des 231 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_21.md.


## Alpha 22

249 textes attendus, tous les champs non modifiés et la conservation exacte des 243 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_22.md.


## Alpha 23

261 textes attendus, tous les champs non modifiés et la conservation exacte des 249 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_23.md.


## Alpha 24

271 textes attendus, tous les champs non modifiés et la conservation exacte des 261 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_24.md.


## Alpha 25

282 textes attendus, tous les champs non modifiés et la conservation exacte des 271 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_25.md.


## Alpha 26

300 textes attendus, tous les champs non modifiés et la conservation exacte des 282 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_26.md.


## Alpha 27

311 textes attendus, tous les champs non modifiés et la conservation exacte des 300 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_27.md.


## Alpha 28

321 textes attendus, tous les champs non modifiés et la conservation exacte des 311 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_28.md.


## Alpha 29

335 textes attendus, tous les champs non modifiés et la conservation exacte des 321 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_29.md.


## Alpha 30

349 textes attendus, tous les champs non modifiés et la conservation exacte des 335 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_30.md.


## Alpha 31

416 textes attendus, tous les champs non modifiés et la conservation exacte des 349 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_31.md.


## Alpha 32

482 textes attendus, tous les champs non modifiés et la conservation exacte des 416 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_32.md.


## Alpha 33

562 textes attendus, tous les champs non modifiés et la conservation exacte des 482 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_33.md.


## Alpha 34

642 textes attendus, tous les champs non modifiés et la conservation exacte des 562 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_34.md.


## Alpha 35

728 textes attendus, tous les champs non modifiés et la conservation exacte des 642 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_35.md.


## Alpha 36

763 textes attendus, tous les champs non modifiés et la conservation exacte des 728 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_36.md.


## Alpha 37

884 textes attendus, tous les champs non modifiés et la conservation exacte des 763 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_37.md.


## Alpha 38

912 textes attendus, tous les champs non modifiés et la conservation exacte des 884 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_38.md.


## Alpha 39

933 textes attendus, tous les champs non modifiés et la conservation exacte des 912 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_39.md.


## Alpha 40

942 textes attendus, tous les champs non modifiés et la conservation exacte des 933 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_40.md.


## Alpha 41

997 textes attendus, tous les champs non modifiés et la conservation exacte des 942 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_41.md.


## Alpha 42

1052 textes attendus, tous les champs non modifiés et la conservation exacte des 997 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_42.md.


## Alpha 43

1104 textes attendus, tous les champs non modifiés et la conservation exacte des 1052 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_43.md.


## Alpha 44

1156 textes attendus, tous les champs non modifiés et la conservation exacte des 1104 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_44.md.


## Alpha 45

1206 textes attendus, tous les champs non modifiés et la conservation exacte des 1156 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_45.md.


## Alpha 46

1242 textes attendus, tous les champs non modifiés et la conservation exacte des 1206 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_46.md.


## Alpha 47

1276 textes attendus, tous les champs non modifiés et la conservation exacte des 1242 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_47.md.


## Alpha 48

1340 textes attendus, tous les champs non modifiés et la conservation exacte des 1276 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_48.md.


## Alpha 49

1350 textes attendus, tous les champs non modifiés et la conservation exacte des 1340 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_49.md.


## Alpha 50

1360 textes attendus, tous les champs non modifiés et la conservation exacte des 1350 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_50.md.


## Alpha 51

1371 textes attendus, tous les champs non modifiés et la conservation exacte des 1360 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_51.md.


## Alpha 52

1381 textes attendus, tous les champs non modifiés et la conservation exacte des 1371 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_52.md.


## Alpha 53

1431 textes attendus, tous les champs non modifiés et la conservation exacte des 1381 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_53.md.


## Alpha 54

1481 textes attendus, tous les champs non modifiés et la conservation exacte des 1431 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_54.md.


## Alpha 55

1509 textes attendus, tous les champs non modifiés et la conservation exacte des 1481 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_55.md.


## Alpha 56

1537 textes attendus, tous les champs non modifiés et la conservation exacte des 1509 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_56.md.


## Alpha 57

1557 textes attendus, tous les champs non modifiés et la conservation exacte des 1537 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_57.md.


## Alpha 58

1577 textes attendus, tous les champs non modifiés et la conservation exacte des 1557 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_58.md.


## Alpha 59

1593 textes attendus, tous les champs non modifiés et la conservation exacte des 1577 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_59.md.


## Alpha 60

1609 textes attendus, tous les champs non modifiés et la conservation exacte des 1593 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_60.md.


## Alpha 61

1645 textes attendus, tous les champs non modifiés et la conservation exacte des 1609 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_61.md.


## Alpha 62

1679 textes attendus, tous les champs non modifiés et la conservation exacte des 1645 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_62.md.


## Alpha 63

1690 textes attendus, tous les champs non modifiés et la conservation exacte des 1679 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_63.md.


## Alpha 64

1701 textes attendus, tous les champs non modifiés et la conservation exacte des 1690 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_64.md.


## Alpha 65

1711 textes attendus, tous les champs non modifiés et la conservation exacte des 1701 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_65.md.


## Alpha 66

1743 textes attendus, tous les champs non modifiés et la conservation exacte des 1711 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_66.md.


## Alpha 67

1775 textes attendus, tous les champs non modifiés et la conservation exacte des 1743 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_67.md.


## Alpha 68

1807 textes attendus, tous les champs non modifiés et la conservation exacte des 1775 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_68.md.


## Alpha 69

1839 textes attendus, tous les champs non modifiés et la conservation exacte des 1807 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_69.md.


## Alpha 70

1871 textes attendus, tous les champs non modifiés et la conservation exacte des 1839 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_70.md.

Le test check_workspace.py pour Alpha 70 vérifie également les 7 642 sources, la compilation et la reconstruction identiques, ainsi que les refus des sources altérées, des doublons, des entrées supprimées et des débordements de crédits.


## Alpha 71

1893 textes attendus, tous les champs non modifiés et la conservation exacte des 1871 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_71.md.


## Alpha 72

1919 textes attendus, tous les champs non modifiés et la conservation exacte des 1893 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_72.md.


## Alpha 73

1945 textes attendus, tous les champs non modifiés et la conservation exacte des 1919 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_73.md.


## Alpha 74

1971 textes attendus, tous les champs non modifiés et la conservation exacte des 1945 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_74.md.


## Alpha 75

1995 textes attendus, tous les champs non modifiés et la conservation exacte des 1971 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_75.md.


## Alpha 76

2025 textes attendus, tous les champs non modifiés et la conservation exacte des 1995 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_76.md.


## Alpha 77

2053 textes attendus, tous les champs non modifiés et la conservation exacte des 2025 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_77.md.


## Alpha 78

2081 textes attendus, tous les champs non modifiés et la conservation exacte des 2053 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_78.md.


## Alpha 79

2111 textes attendus, tous les champs non modifiés et la conservation exacte des 2081 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_79.md.


## Alpha 80

2159 textes attendus, tous les champs non modifiés et la conservation exacte des 2111 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_80.md.

Le test check_workspace.py Alpha 80 passe : 7 642 sources, catalogue vers manifeste puis ROM identiques, refus des sources altérées, doublons, entrées supprimées et débordements de crédits.


## Alpha 81

2185 textes attendus, tous les champs non modifiés et la conservation exacte des 2159 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_81.md.


## Alpha 82

2199 textes attendus, tous les champs non modifiés et la conservation exacte des 2185 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_82.md.


## Alpha 83

2211 textes attendus, tous les champs non modifiés et la conservation exacte des 2199 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_83.md.


## Alpha 84

2221 textes attendus, tous les champs non modifiés et la conservation exacte des 2211 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_84.md.


## Alpha 85

2237 textes attendus, tous les champs non modifiés et la conservation exacte des 2221 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_85.md.


## Alpha 86

2245 textes attendus, tous les champs non modifiés et la conservation exacte des 2237 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_86.md.


## Alpha 87

2257 textes attendus, tous les champs non modifiés et la conservation exacte des 2245 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_87.md.


## Alpha 88

2283 textes attendus, tous les champs non modifiés et la conservation exacte des 2257 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_88.md.


## Alpha 89

2313 textes attendus, tous les champs non modifiés et la conservation exacte des 2283 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_89.md.


## Alpha 90

2329 textes attendus, tous les champs non modifiés et la conservation exacte des 2313 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_90.md.


## Alpha 91

2347 textes attendus, tous les champs non modifiés et la conservation exacte des 2329 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_91.md.


## Alpha 92

2367 textes attendus, tous les champs non modifiés et la conservation exacte des 2347 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_92.md.


## Alpha 93

2385 textes attendus, tous les champs non modifiés et la conservation exacte des 2367 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_93.md.


## Alpha 94

2401 textes attendus, tous les champs non modifiés et la conservation exacte des 2385 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_94.md.


## Alpha 95

2417 textes attendus, tous les champs non modifiés et la conservation exacte des 2401 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_95.md.


## Alpha 96

2447 textes attendus, tous les champs non modifiés et la conservation exacte des 2417 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_96.md.


## Alpha 97

2465 textes attendus, tous les champs non modifiés et la conservation exacte des 2447 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_97.md.


## Alpha 98

2483 textes attendus, tous les champs non modifiés et la conservation exacte des 2465 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_98.md.


## Alpha 99

2515 textes attendus, tous les champs non modifiés et la conservation exacte des 2483 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_99.md.


## Alpha 100

2549 textes attendus, tous les champs non modifiés et la conservation exacte des 2515 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_100.md.

Le test check_workspace.py Alpha 100 passe : 7 642 sources, catalogue vers manifeste puis ROM identiques, refus des sources altérées, doublons, entrées supprimées et débordements de crédits.


## Alpha 101

2569 textes attendus, tous les champs non modifiés et la conservation exacte des 2549 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_101.md.


## Alpha 102

2587 textes attendus, tous les champs non modifiés et la conservation exacte des 2569 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_102.md.


## Alpha 103

2603 textes attendus, tous les champs non modifiés et la conservation exacte des 2587 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_103.md.


## Alpha 104

2619 textes attendus, tous les champs non modifiés et la conservation exacte des 2603 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_104.md.


## Alpha 105

2637 textes attendus, tous les champs non modifiés et la conservation exacte des 2619 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_105.md.


## Alpha 106

2659 textes attendus, tous les champs non modifiés et la conservation exacte des 2637 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_106.md.


## Alpha 107

2687 textes attendus, tous les champs non modifiés et la conservation exacte des 2659 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_107.md.


## Alpha 108

2717 textes attendus, tous les champs non modifiés et la conservation exacte des 2687 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_108.md.


## Alpha 109

2739 textes attendus, tous les champs non modifiés et la conservation exacte des 2717 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_109.md.


## Alpha 110

2763 textes attendus, tous les champs non modifiés et la conservation exacte des 2739 entrées précédentes sont vérifiés. Reconstruction déterministe, références de scripts, limites et patch réappliqué passent. Aucun essai en émulateur. Voir ALPHA_110.md.

Le test check_workspace.py Alpha 110 passe : 7 642 sources, catalogue vers manifeste puis ROM identiques, refus des sources altérées, doublons, entrées supprimées et débordements de crédits.

## Alpha 111

3003 entrées du manifeste vérifiées : sources et contrôles préservés, champs non modifiés identiques, conservation du cumul, reconstruction déterministe et patch réappliqué identique. Les 240 nouvelles entrées depuis Alpha 110 sont provisoires et leur hauteur n’est pas validée. Voir ALPHA_111.md.

## Alpha 112

3243 entrées du manifeste vérifiées : sources et contrôles préservés, champs non modifiés identiques, conservation du cumul, reconstruction déterministe et patch réappliqué identique. Les 480 nouvelles entrées depuis Alpha 110 sont provisoires et leur hauteur n’est pas validée. Voir ALPHA_112.md.

## Alpha 113

3483 entrées du manifeste vérifiées : sources et contrôles préservés, champs non modifiés identiques, conservation du cumul, reconstruction déterministe et patch réappliqué identique. Les 720 nouvelles entrées depuis Alpha 110 sont provisoires et leur hauteur n’est pas validée. Voir ALPHA_113.md.

## Alpha 114

3722 entrées du manifeste vérifiées : sources et contrôles préservés, champs non modifiés identiques, conservation du cumul, reconstruction déterministe et patch réappliqué identique. Les 959 nouvelles entrées depuis Alpha 110 sont provisoires et leur hauteur n’est pas validée. Voir ALPHA_114.md.

## Alpha 115

3962 entrées du manifeste vérifiées : sources et contrôles préservés, champs non modifiés identiques, conservation du cumul, reconstruction déterministe et patch réappliqué identique. Les 1199 nouvelles entrées depuis Alpha 110 sont provisoires et leur hauteur n’est pas validée. Voir ALPHA_115.md.

## Alpha 116

4202 entrées du manifeste vérifiées : sources et contrôles préservés, champs non modifiés identiques, conservation du cumul, reconstruction déterministe et patch réappliqué identique. Les 1439 nouvelles entrées depuis Alpha 110 sont provisoires et leur hauteur n’est pas validée. Voir ALPHA_116.md.

## Alpha 117

4441 entrées du manifeste vérifiées : sources et contrôles préservés, champs non modifiés identiques, conservation du cumul, reconstruction déterministe et patch réappliqué identique. Les 1678 nouvelles entrées depuis Alpha 110 sont provisoires et leur hauteur n’est pas validée. Voir ALPHA_117.md.

## Alpha 118

4681 entrées du manifeste vérifiées : sources et contrôles préservés, champs non modifiés identiques, conservation du cumul, reconstruction déterministe et patch réappliqué identique. Les 1918 nouvelles entrées depuis Alpha 110 sont provisoires et leur hauteur n’est pas validée. Voir ALPHA_118.md.

## Alpha 119

4921 entrées du manifeste vérifiées : sources et contrôles préservés, champs non modifiés identiques, conservation du cumul, reconstruction déterministe et patch réappliqué identique. Les 2158 nouvelles entrées depuis Alpha 110 sont provisoires et leur hauteur n’est pas validée. Voir ALPHA_119.md.

## Alpha 120

5160 entrées du manifeste vérifiées : sources et contrôles préservés, champs non modifiés identiques, conservation du cumul, reconstruction déterministe et patch réappliqué identique. Les 2397 nouvelles entrées depuis Alpha 110 sont provisoires et leur hauteur n’est pas validée. Voir ALPHA_120.md.

## Alpha 121

check_alpha121_review.py, check_release.py 121 et check_workspace.py 121 passent. Les 188 crédits conservés restent identiques octet pour octet. Sources et décisions de relecture incohérentes, doublons, conflits de crédits et débordements sont refusés. Les 164 champs d’objets respectent les budgets d’une ligne pour le nom et quatre lignes pour la description. Le catalogue Alpha 120 passe aussi avec les outils mis à jour. Patch réappliqué identique. Aucun essai en émulateur.

## Conteneur Xdelta compatible — Alpha 121

Le patch courant a un en-tête `d6c3c40000` : VCDIFF version 0, aucun compresseur secondaire ni en-tête applicatif. Encodage et décodage avec xdelta3 3.0.11 ; sortie comparée octet pour octet à la ROM Alpha 121. CRC32 cible 72037C81 et SHA-256 1508a54d2daac3843edb8f71d80ea53d7389bfa53d38f94fb39df81b4a98ca6f inchangés. Le générateur refuse désormais un patch dont cet en-tête n’est pas respecté. Aucun essai direct dans l’interface Xdelta de l’utilisateur.

## Alpha 122 — correction de largeur

Deux répliques vues dans la vidéo ont été reformatées. Reconstruction déterministe, contrôles conservés, patch sans compression secondaire et réapplication identique. ROM CRC32 `4453B46B`, SHA-256 `6737fb4f82f3a352ed02770bdf1e6ed26418b33a091988038b86c489ecd615a0`. Aucun nouvel essai en émulateur effectué.
