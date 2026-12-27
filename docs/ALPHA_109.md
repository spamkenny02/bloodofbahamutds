# Alpha 109 · Matériaux de Shiva ultime

Le manifeste ajoute 22 champs indexés et conserve sans modification les 2717 entrées précédentes. Total : 2739 entrées, soit 2624 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f7f0d2/0 | Âme de Shiva ultime |
| data/text/txt_item.dtx/17f7f0d2/1 | Le cristal de l’âme scellée de / Shiva ultime. |
| data/text/txt_item.dtx/17f7f0dc/0 | Front de Shiva ultime |
| data/text/txt_item.dtx/17f7f0dc/1 | Un éclat de cristal qui / renferme un chant invitant / au sommeil. |
| data/text/txt_item.dtx/17f7f0e6/0 | Poitrine de Shiva ultime |
| data/text/txt_item.dtx/17f7f0e6/1 | Un joyau fascinant qui / captive les regards. |
| data/text/txt_item.dtx/17f7f0f0/0 | Bras de Shiva ultime |
| data/text/txt_item.dtx/17f7f0f0/1 | Un fragment de pierre lisse / qui fond si on le touche trop. |
| data/text/txt_item.dtx/17f7f0fa/0 | Ventre de Shiva ultime |
| data/text/txt_item.dtx/17f7f0fa/1 | Une poudre fraîche aux / propriétés apaisantes. |
| data/text/txt_item.dtx/17f7f104/0 | Taille de Shiva ultime |
| data/text/txt_item.dtx/17f7f104/1 | Un minerai au parfum sucré, / apprécié des femmes. |
| data/text/txt_item.dtx/17f7f10e/0 | Cuisses de Shiva ultime |
| data/text/txt_item.dtx/17f7f10e/1 | Une poudre qui a le pouvoir / d’attirer les monstres. |
| data/text/txt_item.dtx/17f7f118/0 | Genou de Shiva ultime |
| data/text/txt_item.dtx/17f7f118/1 | Une poudre qui procure la / sérénité, mais crée une / dépendance. |
| data/text/txt_item.dtx/17f7f122/0 | Nef de Shiva ultime |
| data/text/txt_item.dtx/17f7f122/1 | Un éclat de joyau / transparent qui évoque une / terre de glace. |
| data/text/txt_item.dtx/17f7f12c/0 | Éventail de Shiva ultime |
| data/text/txt_item.dtx/17f7f12c/1 | Un éventail très luxueux et / lourd, assez peu pratique. |
| data/text/txt_item.dtx/17f7f140/0 | Armure de Shiva ultime |
| data/text/txt_item.dtx/17f7f140/1 | Une armure qui révèle son / véritable effet grâce à un / agencement parfait. |

## Vérifications

Le test check_release.py 109 compare les 2739 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `AF10D6ED`, SHA-256 `c8e0f2601d4ba4e4c35bbdefc335d25ceca382699dbcd03cd6f5dd906a320d9c`.
- Patch de 67391 octets, SHA-256 `6a160f212fdabf80ec42a47bcdd740cfaf55379b697159ad110820c51b4354de`.

Manifeste translations/alpha-109.json et rapport reports/build-alpha-109.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
