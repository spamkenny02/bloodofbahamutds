# Alpha 38 · Tablettes et loterie

Le manifeste ajoute 28 champs indexés et conserve sans modification les 884 entrées précédentes. Total : 912 entrées, soit 827 champs DTX, 18 champs événementiels et 67 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_lot.dtx/1860d8a4/0 | Garapon |
| data/text/txt_lot.dtx/1860d908/0 | Koi-koi |
| data/text/txt_lot.dtx/1860d96c/0 | Gros lot |
| data/text/txt_lot.dtx/1860d9d0/0 | Chinchirorin |
| data/text/txt_lot.dtx/1860da34/0 | Gros joueur |
| data/text/txt_lot.dtx/1860da98/0 | Tapis |
| data/text/txt_lot.dtx/1860dafc/0 | Kokushi musou |
| data/text/txt_lot.dtx/1860db60/0 | Zocchièdre |
| data/text/txt_unlock.dtx/18701e68/0 | Tablette de fer noir |
| data/text/txt_unlock.dtx/18702250/0 | Tablette écarlate |
| data/text/txt_unlock.dtx/18702638/0 | Tablette de craie |
| data/text/txt_unlock.dtx/18702a20/0 | Tablette de givre |
| data/text/txt_unlock.dtx/18702e08/0 | Tablette de terre |
| data/text/txt_unlock.dtx/187031f0/0 | Tablette des sommets |
| data/text/txt_unlock.dtx/187035d8/0 | Tablette de mithril |
| data/text/txt_unlock.dtx/187039c0/0 | Tablette ardente |
| data/text/txt_unlock.dtx/18703da8/0 | Tablette des ténèbres |
| data/text/txt_unlock.dtx/18704190/0 | Tablette des larmes de glace |
| data/text/txt_unlock.dtx/18704578/0 | Gilgamesh Oméga / est descellé ! |
| data/text/txt_unlock.dtx/18704960/0 | Ifrit de mort est descellé ! |
| data/text/txt_unlock.dtx/18704d48/0 | Croc noir est descellé ! |
| data/text/txt_unlock.dtx/18705130/0 | Shiva Kali est descellée ! |
| data/text/txt_unlock.dtx/18705518/0 | Goliath est descellé ! |
| data/text/txt_unlock.dtx/18705900/0 | Gigant d’outre-monde / est descellé ! |
| data/text/txt_unlock.dtx/18705ce8/0 | Fenrir d’outre-monde / est descellé ! |
| data/text/txt_unlock.dtx/187060d0/0 | Ifrit d’outre-monde / est descellé ! |
| data/text/txt_unlock.dtx/187064b8/0 | Gilgamesh d’outre-monde / est descellé ! |
| data/text/txt_unlock.dtx/187068a0/0 | Shiva d’outre-monde / est descellée ! |

## Vérifications

Le test check_release.py 38 compare les 912 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `4FFADC28`, SHA-256 `2781a4c703f2880f3f457131e8a92f507ab607cc8b443ecaa8e60f492cd3ee3c`.
- Patch de 17042 octets, SHA-256 `904374d75dbac4c9d1e8a2d9dae9b9a855cbd030181060e0eb821ac2f831fc8f`.

Manifeste translations/alpha-38.json et rapport reports/build-alpha-38.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
