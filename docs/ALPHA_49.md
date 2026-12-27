# Alpha 49 · Résumés de missions I

Le manifeste ajoute 10 champs indexés et conserve sans modification les 1340 entrées précédentes. Total : 1350 entrées, soit 1235 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_quest.dtx/1814b41a/1 | Gigant s’est éveillé. / Un invocateur descend / sur la terre assombrie. / Le combat du monde débute ! |
| data/text/txt_quest.dtx/1814b424/1 | Sept guerriers défient / leur destin de ruine. / Vise l’entrée qui mène / à la bataille des géants ! |
| data/text/txt_quest.dtx/1814b42e/1 | Le combat contre Gigant / le manchot commence. / Trouve la source de sa force / pour prendre l’avantage ! |
| data/text/txt_quest.dtx/1814b438/1 | Le combat continue. / Pour immobiliser Gigant, / <FF57><FF30><FF30><FF30><FF30><FF30><FF30> semble avoir / un plan de contre-attaque… |
| data/text/txt_quest.dtx/1814b442/1 | Le dernier combat oppose / <FF53><FF30><FF30><FF30><FF30><FF30><FF30> et ses amis à Gigant. / Rendors le géant manchot / pour retrouver votre patrie ! |
| data/text/txt_quest.dtx/1814db2a/1 | Le combat contre Fenrir / commence. Pourquoi le vieux / <FF58><FF30><FF30><FF30><FF30><FF30><FF30> poursuit-il le loup / d’argent depuis si longtemps ? |
| data/text/txt_quest.dtx/1814db34/1 | Le groupe poursuit Fenrir. / Le vieux <FF58><FF30><FF30><FF30><FF30><FF30><FF30> accomplira-t-il / enfin la promesse faite / à son amour il y a mille ans ? |
| data/text/txt_quest.dtx/1814db3e/1 | <FF53><FF30><FF30><FF30><FF30><FF30><FF30> et ses amis sont rejoints / par <FF55><FF30><FF30><FF30><FF30><FF30><FF30>. Aslan cherche sa mémoire. / Chacun porte ses espoirs / dans le combat contre Fenrir. |
| data/text/txt_quest.dtx/1814db48/1 | <FF58><FF30><FF30><FF30><FF30><FF30><FF30> parle du destin du monde. / Pourquoi ce geste du géant ? / Vise les points faibles / de Fenrir et termine le duel ! |
| data/text/txt_quest.dtx/1814db52/1 | <FF58><FF30><FF30><FF30><FF30><FF30><FF30> et Fenrir vont régler / un conflit vieux de mille ans. / Rassemble toutes tes forces / pour remporter l’ultime duel ! |

## Vérifications

Le test check_release.py 49 compare les 1350 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `43B09950`, SHA-256 `3414407ba134c6793e4d4b8f57bb67ac6edf0382ae96e3a77e6c7d5c90472cdf`.
- Patch de 29222 octets, SHA-256 `0a389b4900edbed4ecaa48d5f6509151dc7c20969e925a2ef20749c837000747`.

Manifeste translations/alpha-49.json et rapport reports/build-alpha-49.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
