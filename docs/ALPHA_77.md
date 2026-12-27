# Alpha 77 · Tenues sacrées et armures

Le manifeste ajoute 28 champs indexés et conserve sans modification les 2025 entrées précédentes. Total : 2053 entrées, soit 1938 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f62fe0/0 | Frac de corsaire |
| data/text/txt_item.dtx/17f62fe0/1 | Résiste à la glace. La tenue / de combat d’un pirate qui / ravageait les mers gelées. |
| data/text/txt_item.dtx/17f63012/0 | Manteau du vagabond |
| data/text/txt_item.dtx/17f63012/1 | Résiste à la glace. Une tenue / de guerre sacrée portée par / un voyageur quittant Shiva. |
| data/text/txt_item.dtx/17f62ffe/0 | Tenue de bravoure |
| data/text/txt_item.dtx/17f62ffe/1 | Une vaillante tenue de / guerre sacrée qui dégage / l’allure d’un héros. |
| data/text/txt_item.dtx/17f63008/0 | Jaseran |
| data/text/txt_item.dtx/17f63008/1 | Résiste au feu. Une tenue de / guerre sacrée portée par un / stratège d’Ifrit. |
| data/text/txt_item.dtx/17f6301c/0 | Brigandine |
| data/text/txt_item.dtx/17f6301c/1 | Résiste à la foudre. Une / noble tenue de guerre sacrée / transmise à Fenrir. |
| data/text/txt_item.dtx/17f63026/0 | Habit de yaksha |
| data/text/txt_item.dtx/17f63026/1 | Résiste aux ténèbres. Une / tenue de guerre sacrée / portée par un assassin / légendaire. |
| data/text/txt_item.dtx/17f63382/0 | Armure de plates |
| data/text/txt_item.dtx/17f63382/1 | Une armure faite d’acier / extrait d’un géant. |
| data/text/txt_item.dtx/17f633aa/0 | Armure chromée |
| data/text/txt_item.dtx/17f633aa/1 | Une armure d’un noir luisant, / couverte d’une peinture / antirouille. |
| data/text/txt_item.dtx/17f6338c/0 | Cotte de mailles Fûma |
| data/text/txt_item.dtx/17f6338c/1 | Une solide armure prisée des / soldats qui traversent les / terres sauvages. |
| data/text/txt_item.dtx/17f633a0/0 | Vermillon |
| data/text/txt_item.dtx/17f633a0/1 | Résiste à la foudre. Une / armure qui rassure un peu / face aux éclairs. |
| data/text/txt_item.dtx/17f63396/0 | Armure du guerrier |
| data/text/txt_item.dtx/17f63396/1 | Une armure d’acier bien / aérée pour combattre au / frais. |
| data/text/txt_item.dtx/17f633c8/0 | Armure moderne |
| data/text/txt_item.dtx/17f633c8/1 | Une armure imposante / offerte en hommage à la / bravoure d’un guerrier. |
| data/text/txt_item.dtx/17f633b4/0 | Grande armure des brumes |
| data/text/txt_item.dtx/17f633b4/1 | Une armure portée par les / guerriers de Gigant lorsqu’ils / partaient en guerre. |
| data/text/txt_item.dtx/17f633be/0 | Cuirasse du démon de feu |
| data/text/txt_item.dtx/17f633be/1 | Résiste au feu. Une armure / de guerrier forgée dans les / flammes infernales d’Ifrit. |

## Vérifications

Le test check_release.py 77 compare les 2053 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `273D3F8E`, SHA-256 `8f9537df4eabee89c41f871392d2d9c9ec58c6949cc95643a47dcdc5688da1aa`.
- Patch de 52478 octets, SHA-256 `a73730aa22d159c4386fe1a7a4317beedf03170a98420f8b8d7b0d92e01d4962`.

Manifeste translations/alpha-77.json et rapport reports/build-alpha-77.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
