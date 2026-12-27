# Alpha 51 · Résumés de l’histoire I

Le manifeste ajoute 11 champs indexés et conserve sans modification les 1360 entrées précédentes. Total : 1371 entrées, soit 1256 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_quest.dtx/1814b410/1 | Au réveil des géants, les / peuples perdirent leur foyer. / Seuls <FF53><FF30><FF30><FF30><FF30><FF30><FF30> et ses amis rêvaient encore de les rendormir. (Pas de mission) |
| data/text/txt_quest.dtx/1814db20/1 | Gigant est tombé. Les sept / guerriers gagnent Fenrir, / patrie du vieux <FF58><FF30><FF30><FF30><FF30><FF30><FF30>. Vaincront-ils ce loup vif ? (Pas de mission) |
| data/text/txt_quest.dtx/18150230/1 | Fenrir vaincu, <FF58><FF30><FF30><FF30><FF30><FF30><FF30> et ses amis font un nouveau serment. En route vers une autre patrie, Ifrit les attend. (Pas de mission) |
| data/text/txt_quest.dtx/18152940/1 | Touché par l’amitié de <FF53><FF30><FF30><FF30><FF30><FF30><FF30>, <FF56><FF30><FF30><FF30><FF30><FF30><FF30> promet de poursuivre le voyage. Une ombre aux lames sinistres fend les nuages ! (Pas de mission) |
| data/text/txt_quest.dtx/18155050/1 | Pourquoi Aslan bloque-t-il <FF53><FF30><FF30><FF30><FF30><FF30><FF30> ? Que cache le sang du dragon ? <FF57><FF30><FF30><FF30><FF30><FF30><FF30> guide le groupe vers Shiva et ses neiges. (Pas de mission) |
| data/text/txt_quest.dtx/1815505a/1 | Cherchant le destin des / invocateurs, <FF53><FF30><FF30><FF30><FF30><FF30><FF30> et les siens reçoivent l’accueil glacé de Shiva. Quelle vérité cache ce pays pieux ? |
| data/text/txt_quest.dtx/18155064/1 | Revenir au pays abandonné / trouble <FF57><FF30><FF30><FF30><FF30><FF30><FF30>. Pour neutraliser la reine des glaces, suis l’avis de <FF57><FF30><FF30><FF30><FF30><FF30><FF30> et frappe son éventail ! |
| data/text/txt_quest.dtx/1815506e/1 | <FF57><FF30><FF30><FF30><FF30><FF30><FF30> a quitté sa patrie. Quel triste secret des prêtresses révèle-t-il ? Faut-il détruire Shiva pour libérer son peuple ? |
| data/text/txt_quest.dtx/18155078/1 | <FF53><FF30><FF30><FF30><FF30><FF30><FF30> et ses amis poursuivent Shiva, mais un puissant ennemi leur barre encore la route. Combattre sans blesser : un rêve ? |
| data/text/txt_quest.dtx/18155082/1 | Une terrible vérité sur les / prêtresses de Shiva attend <FF53><FF30><FF30><FF30><FF30><FF30><FF30>. Le duel du destin entre <FF53><FF30><FF30><FF30><FF30><FF30><FF30> et Aslan pour la succession approche ! |
| data/text/txt_quest.dtx/18157760/1 | Adieu au triste destin des / prêtresses de Shiva. Guidés / par l’invocation, <FF53><FF30><FF30><FF30><FF30><FF30><FF30> et les siens affrontent le temps. (Pas de mission) |

## Vérifications

Le test check_release.py 51 compare les 1371 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `6FD1CF29`, SHA-256 `25e4f5b23f5fe4e3891dc6d75c24e56043c76eb743ddb0006094469677c0c281`.
- Patch de 30768 octets, SHA-256 `e6a1992430ad9d02b8b2e68a28b84cc9f92bd39835040a060864e7c007525abc`.

Manifeste translations/alpha-51.json et rapport reports/build-alpha-51.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
