# Alpha 101 · Matériaux de Durga I

Le manifeste ajoute 20 champs indexés et conserve sans modification les 2549 entrées précédentes. Total : 2569 entrées, soit 2454 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f7c5da/0 | Âme de Durga |
| data/text/txt_item.dtx/17f7c5da/1 | La dernière larme versée par / la reine de cuivre rouge. |
| data/text/txt_item.dtx/17f7c5e4/0 | Œil de Durga |
| data/text/txt_item.dtx/17f7c5e4/1 | L’œil de Durga, qui dégage / une chaleur brûlante lorsqu’un / homme le tient. |
| data/text/txt_item.dtx/17f7c5ee/0 | Yeux composés de Durga |
| data/text/txt_item.dtx/17f7c5ee/1 | Les yeux composés du visage / dorsal, empreints d’une / profonde tristesse. |
| data/text/txt_item.dtx/17f7c5f8/0 | Main de Durga |
| data/text/txt_item.dtx/17f7c5f8/1 | Un minerai gratté sur la main / de Durga. |
| data/text/txt_item.dtx/17f7c602/0 | Nodachi de Durga |
| data/text/txt_item.dtx/17f7c602/1 | Le sabre de Durga, abattu / avec colère. |
| data/text/txt_item.dtx/17f7c60c/0 | Grand sabre de Durga |
| data/text/txt_item.dtx/17f7c60c/1 | Le sabre de Durga, abattu / avec gourmandise. |
| data/text/txt_item.dtx/17f7c616/0 | Sabre de feu de Durga |
| data/text/txt_item.dtx/17f7c616/1 | Le sabre de Durga, abattu / avec luxure. |
| data/text/txt_item.dtx/17f7c620/0 | Sabre de givre de Durga |
| data/text/txt_item.dtx/17f7c620/1 | Le sabre de Durga, abattu / avec déchéance. |
| data/text/txt_item.dtx/17f7c62a/0 | Sabre de foudre de Durga |
| data/text/txt_item.dtx/17f7c62a/1 | Le sabre de Durga, abattu / avec jalousie. |
| data/text/txt_item.dtx/17f7c634/0 | Sabre noir de Durga |
| data/text/txt_item.dtx/17f7c634/1 | Le sabre de Durga, abattu / avec orgueil. |

## Vérifications

Le test check_release.py 101 compare les 2569 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `9DEB9EF9`, SHA-256 `b9b1c9181cde1c5f4529748a77f1ad9bb546dc6b281306a673c74c662bdce520`.
- Patch de 63442 octets, SHA-256 `0eece337347c347f37737b4ae33af7301579ef0be6309623bb77f180e395e7ce`.

Manifeste translations/alpha-101.json et rapport reports/build-alpha-101.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
