# Alpha 73 · Lances élémentaires

Le manifeste ajoute 26 champs indexés et conserve sans modification les 1919 entrées précédentes. Total : 1945 entrées, soit 1830 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f61d3e/0 | Pertuisane |
| data/text/txt_item.dtx/17f61d3e/1 | Une lance de fête qui célèbre / les dieux et la joie des / récoltes abondantes. |
| data/text/txt_item.dtx/17f61c6c/0 | Cassandre |
| data/text/txt_item.dtx/17f61c6c/1 | Une lance à trois pointes / assemblée avec des griffes / de chauves-souris des / ténèbres. |
| data/text/txt_item.dtx/17f61c58/0 | Trishula |
| data/text/txt_item.dtx/17f61c58/1 | Une lance à trois pointes / garnie d’écailles de poissons / abyssaux dormant sous les / glaciers. |
| data/text/txt_item.dtx/17f61c80/0 | Dard |
| data/text/txt_item.dtx/17f61c80/1 | Une lance de feu à deux / pointes, à l’image des cornes / d’un dieu démon déchaîné. |
| data/text/txt_item.dtx/17f61d16/0 | Shiranui, lance de feu |
| data/text/txt_item.dtx/17f61d16/1 | Une lance de roche ardente / faite de lave volcanique / refroidie et durcie. |
| data/text/txt_item.dtx/17f61d20/0 | Otegine, lance de glace |
| data/text/txt_item.dtx/17f61d20/1 | Une lance de roche glacée / taillée dans un bloc de neige / des terres froides. |
| data/text/txt_item.dtx/17f61d48/0 | Claymore |
| data/text/txt_item.dtx/17f61d48/1 | Une lance de fête qui rend / grâce au dieu du feu pour la / bonne santé. |
| data/text/txt_item.dtx/17f61c8a/0 | Cocyte |
| data/text/txt_item.dtx/17f61c8a/1 | Une lance de glace à deux / pointes, à l’image de la / couronne d’une belle reine. |
| data/text/txt_item.dtx/17f61d2a/0 | Kamui, lance de foudre |
| data/text/txt_item.dtx/17f61d2a/1 | Une lance de roche / foudroyante extraite des / parois d’une mine d’or. |
| data/text/txt_item.dtx/17f61c94/0 | Foudre en boule |
| data/text/txt_item.dtx/17f61c94/1 | Une lance de foudre à deux / pointes, à l’image des crocs / d’un loup solitaire. |
| data/text/txt_item.dtx/17f61cd0/0 | Pique alêne |
| data/text/txt_item.dtx/17f61cd0/1 | Une lance d’arts martiaux / ceinte d’un tissu noir tissé de / fils maudits des ténèbres. |
| data/text/txt_item.dtx/17f61c9e/0 | Derringer |
| data/text/txt_item.dtx/17f61c9e/1 | Une lance de ténèbres à deux / pointes, à l’image des cornes / du gardien du purgatoire. |
| data/text/txt_item.dtx/17f61d0c/0 | Lance en croix lunaire |
| data/text/txt_item.dtx/17f61d0c/1 | Une lance en croix qui / montrerait la voie sous la / lune. |

## Vérifications

Le test check_release.py 73 compare les 1945 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `99EED9BB`, SHA-256 `0457a7c8b174fb430ce912ce627847c0712f6852e548ee9be3738f12b8bafed3`.
- Patch de 49620 octets, SHA-256 `7b399c1ed3b07f2232a00c171900c7eb4e72f07dbf1ccba5eb4aa1196e9e0af0`.

Manifeste translations/alpha-73.json et rapport reports/build-alpha-73.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
