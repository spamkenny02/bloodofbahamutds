# Alpha 76 · Vêtements et tenues légères

Le manifeste ajoute 30 champs indexés et conserve sans modification les 1995 entrées précédentes. Total : 2025 entrées, soit 1910 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f62f91/0 | Habit d’invocateur |
| data/text/txt_item.dtx/17f62f91/1 | Une tenue sobre portée par / les invocateurs durant leur / entraînement. |
| data/text/txt_item.dtx/17f62f92/0 | Tenue de héros |
| data/text/txt_item.dtx/17f62f92/1 | Une réplique portée par les / jeunes gens qui rêvent de / devenir des héros. |
| data/text/txt_item.dtx/17f62f93/0 | Kimono de Gigant |
| data/text/txt_item.dtx/17f62f93/1 | Un kimono autrefois à la / mode à Gigant. Il sent bon. |
| data/text/txt_item.dtx/17f62f94/0 | Uniforme d’Ifrit |
| data/text/txt_item.dtx/17f62f94/1 | Un uniforme de l’armée / d’Ifrit, usé par d’innombrables / combats. |
| data/text/txt_item.dtx/17f62f95/0 | Manteau de tireur |
| data/text/txt_item.dtx/17f62f95/1 | Un manteau porté par les / tireurs errants. |
| data/text/txt_item.dtx/17f62f96/0 | Haillons de Fenrir |
| data/text/txt_item.dtx/17f62f96/1 | Les vêtements d’un voyageur / loup errant, portés depuis / mille ans. |
| data/text/txt_item.dtx/17f62fb8/0 | Cuir pourpre |
| data/text/txt_item.dtx/17f62fb8/1 | Résiste à la foudre. Une / tenue légère en peau de / géant teinte à l’herbe / violette. |
| data/text/txt_item.dtx/17f62f9a/0 | Armure de cuir |
| data/text/txt_item.dtx/17f62f9a/1 | Une tenue légère faite de / peau de géant tannée. |
| data/text/txt_item.dtx/17f62fa4/0 | Cuir rouge |
| data/text/txt_item.dtx/17f62fa4/1 | Résiste au feu. Une tenue / légère où sont cousues des / flammes cramoisies. |
| data/text/txt_item.dtx/17f62fc2/0 | Cuir noir |
| data/text/txt_item.dtx/17f62fc2/1 | Une tenue légère teintée du / noir de la révolte contre les / géants. |
| data/text/txt_item.dtx/17f62fae/0 | Cuir bleu |
| data/text/txt_item.dtx/17f62fae/1 | Résiste à la glace. Une tenue / légère en peau de géant / teinte au bleu du ciel. |
| data/text/txt_item.dtx/17f62fea/0 | Combinaison de caoutchouc |
| data/text/txt_item.dtx/17f62fea/1 | Résiste à la foudre. Une / tenue de combat qui épouse / étroitement le corps. |
| data/text/txt_item.dtx/17f62fcc/0 | Tenue furtive |
| data/text/txt_item.dtx/17f62fcc/1 | Une tenue de combat / camouflée pour combattre / dans les angles morts des / géants. |
| data/text/txt_item.dtx/17f62ff4/0 | Habit noir |
| data/text/txt_item.dtx/17f62ff4/1 | Résiste aux ténèbres. La / tenue de combat d’un / assassin tapi dans l’ombre. |
| data/text/txt_item.dtx/17f62fd6/0 | Pourpoint rubis |
| data/text/txt_item.dtx/17f62fd6/1 | Une belle tenue de combat / portée par de fiers / chasseurs. |

## Vérifications

Le test check_release.py 76 compare les 2025 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `709D4B41`, SHA-256 `6d57533a3658e7dcf653b796a73366edc3bafd2cd3f1d6d4eff1953c6648efc2`.
- Patch de 51683 octets, SHA-256 `4a880eebaad1996d4ff346dd74838223b5c607d8d4215adf24f653d4401649e9`.

Manifeste translations/alpha-76.json et rapport reports/build-alpha-76.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
