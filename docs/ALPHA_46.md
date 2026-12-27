# Alpha 46 · Titres honorifiques I

Le manifeste ajoute 36 champs indexés et conserve sans modification les 1206 entrées précédentes. Total : 1242 entrées, soit 1127 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_honor.dtx/184253ca/0 | Sauveur de Gigant |
| data/text/txt_honor.dtx/184253ca/1 | Preuve qu’un sauveur / a rendormi Gigant, / premier des géants, / en digne héros du monde. |
| data/text/txt_honor.dtx/184253d4/0 | Bourrasque de Fenrir |
| data/text/txt_honor.dtx/184253d4/1 | Preuve qu’un héros naissant / a vaincu Fenrir, / le deuxième géant, / pour viser plus haut. |
| data/text/txt_honor.dtx/184253de/0 | Héros ardent d’Ifrit |
| data/text/txt_honor.dtx/184253de/1 | Preuve qu’un guerrier ardent / a scellé le troisième géant / et apaisé le chagrin / du peuple des soldats. |
| data/text/txt_honor.dtx/184253e8/0 | Lumière du purgatoire |
| data/text/txt_honor.dtx/184253e8/1 | Preuve qu’un espoir du monde / a vaincu Gilgamesh / et juré de défier / le mythe du purgatoire. |
| data/text/txt_honor.dtx/184253f2/0 | Lame de givre de Shiva |
| data/text/txt_honor.dtx/184253f2/1 | Preuve qu’un guerrier glacé / a vaincu le cinquième géant / et appris le triste destin / des prêtresses de Shiva. |
| data/text/txt_honor.dtx/184253fc/0 | Maître du temps |
| data/text/txt_honor.dtx/184253fc/1 | Preuve d’un vainqueur / du sixième défi, le corridor / creux du temps, digne / d’approcher la vérité. |
| data/text/txt_honor.dtx/18425406/0 | Héritier du sang du dragon |
| data/text/txt_honor.dtx/18425406/1 | Preuve d’un véritable héros / qui libère le monde du mythe / mensonger de Bahamut / pour créer un monde nouveau. |
| data/text/txt_honor.dtx/1842542e/0 | Arme ultime Oméga |
| data/text/txt_honor.dtx/1842542e/1 | Preuve d’amitié, d’effort / et de victoire sur / Gilgamesh Oméga, / le colosse mutant. |
| data/text/txt_honor.dtx/18425438/0 | Maître de la mort |
| data/text/txt_honor.dtx/18425438/1 | Preuve du survivant / d’un duel à mort qui a / infligé la vraie mort / à l’immortel Ifrit de mort. |
| data/text/txt_honor.dtx/18425442/0 | Chasseur légendaire |
| data/text/txt_honor.dtx/18425442/1 | Preuve qu’un chasseur expert / a abattu Croc noir, / le vieux loup électrique / aux crocs ténébreux. |
| data/text/txt_honor.dtx/1842544c/0 | Sans artifices |
| data/text/txt_honor.dtx/1842544c/1 | Preuve qu’un brave a / dépouillé Shiva Kali, / l’incarnation légendaire, / pour révéler sa vraie forme. |
| data/text/txt_honor.dtx/18425456/0 | Grand chef bagarreur |
| data/text/txt_honor.dtx/18425456/1 | Preuve d’un grand frère / fiable qui a précipité / le puissant Goliath / sous la mer de nuages. |
| data/text/txt_honor.dtx/18425460/0 | Chef de l’ombre |
| data/text/txt_honor.dtx/18425460/1 | Preuve du chef légendaire / qui a invoqué puis écrasé / Gigant d’outre-monde, / le pire chef des géants. |
| data/text/txt_honor.dtx/1842546a/0 | Chasseur de bêtes féroces |
| data/text/txt_honor.dtx/1842546a/1 | Nom offert au chasseur / d’une adresse divine qui a / englouti dans les nuages / Fenrir d’outre-monde. |
| data/text/txt_honor.dtx/18425474/0 | Médaille de Ferroll |
| data/text/txt_honor.dtx/18425474/1 | Honneur suprême d’Ifrit / pour avoir repoussé / l’envahisseur et sauvé / le monde. (Ancien sergent) |
| data/text/txt_honor.dtx/1842547e/0 | Prince des enfers |
| data/text/txt_honor.dtx/1842547e/1 | Preuve du héros qui a / banni Gilgamesh / d’outre-monde et rendu / son nom célèbre ailleurs. |
| data/text/txt_honor.dtx/18425488/0 | Les ruses de Shiva |
| data/text/txt_honor.dtx/18425488/1 | Preuve d’un chercheur / infatigable qui a bravé / le blizzard pour gagner / un royaume hors des mythes. |
| data/text/txt_honor.dtx/18427ada/0 | Jeune samouraï de Gigant |
| data/text/txt_honor.dtx/18427ada/1 | La voie des armes de Gigant / est celle du cœur. / Une seule victoire ne fait / pas un véritable guerrier. |

## Vérifications

Le test check_release.py 46 compare les 1242 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `9082C595`, SHA-256 `390fb71d0dc7f2787dfc9ca572cbea138b2d4cbc713865a1d70aa29f25505ea7`.
- Patch de 26089 octets, SHA-256 `5bfcee4e56b7922322a481d75c5a13e198107d4095169f2bd6e38a548aa7409b`.

Manifeste translations/alpha-46.json et rapport reports/build-alpha-46.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
