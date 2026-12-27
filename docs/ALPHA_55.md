# Alpha 55 · Premiers bâtons I

Le manifeste ajoute 28 champs indexés et conserve sans modification les 1481 entrées précédentes. Total : 1509 entrées, soit 1394 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f60e66/0 | Sora, sabre secret |
| data/text/txt_item.dtx/17f60e66/1 | Un katana légendaire scellé / au plus profond de la mer de / nuages. |
| data/text/txt_item.dtx/17f6105a/0 | Bâton de corail |
| data/text/txt_item.dtx/17f6105a/1 | Un bâton artisanal / soigneusement taillé dans un / beau corail. |
| data/text/txt_item.dtx/17f61082/0 | Bâton de mage |
| data/text/txt_item.dtx/17f61082/1 | Un bâton taillé dans un chêne / réputé pour renforcer la / magie. |
| data/text/txt_item.dtx/17f6106e/0 | Bâton de corail bleu |
| data/text/txt_item.dtx/17f6106e/1 | Un bâton magique fait avec / amitié dans un corail / résistant au froid. |
| data/text/txt_item.dtx/17f61064/0 | Bâton de corail rouge |
| data/text/txt_item.dtx/17f61064/1 | Un bâton magique fait avec / courage dans un corail / résistant au feu. |
| data/text/txt_item.dtx/17f610a0/0 | Bâton d’argent |
| data/text/txt_item.dtx/17f610a0/1 | Un bâton de glace orné d’un / joyau taillé dans une neige / glacée. |
| data/text/txt_item.dtx/17f61078/0 | Bâton de corail violet |
| data/text/txt_item.dtx/17f61078/1 | Un bâton magique sincère / taillé dans un corail résistant / à la foudre. |
| data/text/txt_item.dtx/17f6108c/0 | Bâton séraphique |
| data/text/txt_item.dtx/17f6108c/1 | Un bâton magique frais qui / garde le parfum des jeunes / pousses. |
| data/text/txt_item.dtx/17f61172/0 | Sceptre de l’aurore |
| data/text/txt_item.dtx/17f61172/1 | Un bâton à joyau de foudre / qui déborde soudain d’énergie / et d’entrain. |
| data/text/txt_item.dtx/17f610e6/0 | Pow-wow |
| data/text/txt_item.dtx/17f610e6/1 | Un bâton de danseur qui / maudit les ténèbres et / souhaite de mauvaises / récoltes. |
| data/text/txt_item.dtx/17f610be/0 | Conte de fées |
| data/text/txt_item.dtx/17f610be/1 | Un bâton de danseur doux qui / unit les cœurs de ses / compagnons. |
| data/text/txt_item.dtx/17f610c8/0 | Raqs Sharqi |
| data/text/txt_item.dtx/17f610c8/1 | Un bâton de danseur joyeux / qui chasse la brume et / appelle le ciel clair. |
| data/text/txt_item.dtx/17f610d2/0 | Mazurka |
| data/text/txt_item.dtx/17f610d2/1 | Un bâton de danseur qui / apaise les neiges et prie pour / de bonnes récoltes. |
| data/text/txt_item.dtx/17f610dc/0 | Giretor |
| data/text/txt_item.dtx/17f610dc/1 | Un bâton de danseur qui / appelle les orages et implore / la pluie. |

## Vérifications

Le test check_release.py 55 compare les 1509 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `57F0E577`, SHA-256 `45459d1a9bbb81b7fa097df85fb803c1a520d10ed7d25e9707e50d145db45508`.
- Patch de 34549 octets, SHA-256 `16a5516545a7baf133e824fc90cc507e73f71eb949352a3b7befd5cbec4e71c1`.

Manifeste translations/alpha-55.json et rapport reports/build-alpha-55.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
