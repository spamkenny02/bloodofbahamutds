# Alpha 58 · Titres de chasse et de combat II

Le manifeste ajoute 20 champs indexés et conserve sans modification les 1557 entrées précédentes. Total : 1577 entrées, soit 1462 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_honor.dtx/18427e68/0 | Souverain d’Altair |
| data/text/txt_honor.dtx/18427e68/1 | Titre d’un héros résolu qui, / face aux dragons divins, / veut aussi saisir la vérité du / monde. |
| data/text/txt_honor.dtx/18427e72/0 | Briseur du mythe des géants |
| data/text/txt_honor.dtx/18427e72/1 | Preuve d’un grand héros qui / a repoussé les dragons divins / de Bahamut et brisé le mythe / originel. |
| data/text/txt_honor.dtx/18427f26/0 | Un serment éternel au ciel |
| data/text/txt_honor.dtx/18427f26/1 | Titre d’un véritable héros qui / poursuit le combat pour / apaiser tous les géants dans / un monde sans dieux. |
| data/text/txt_honor.dtx/18427f30/0 | Messager de la vie paisible |
| data/text/txt_honor.dtx/18427f30/1 | Titre d’un héros dont les liens / avec ses compagnons se / renforcent et deviendront / une légende pour la postérité. |
| data/text/txt_honor.dtx/18427f3a/0 | Créateur d’un nouveau mythe |
| data/text/txt_honor.dtx/18427f3a/1 | Preuve d’un héros qui a / repoussé les plus forts / dragons divins de Bahamut et / créé un nouveau mythe. |
| data/text/txt_honor.dtx/1842a1ea/0 | Vagabond de la Brume / cachée |
| data/text/txt_honor.dtx/1842a1ea/1 | Preuve d’un guerrier errant / qui pratique l’art antique de / la Brume cachée de Gigant / pour progresser. |
| data/text/txt_honor.dtx/1842a1f4/0 | Garde de la Brume cachée |
| data/text/txt_honor.dtx/1842a1f4/1 | Adepte du mystérieux art de / la Brume cachée, réputé / assez puissant pour apaiser à / coup sûr Gigant. |
| data/text/txt_honor.dtx/1842a1fe/0 | Maître de la Brume cachée |
| data/text/txt_honor.dtx/1842a1fe/1 | Preuve d’un expert de l’art / de la Brume cachée de / Gigant, autorisé à guider la / génération suivante. |
| data/text/txt_honor.dtx/1842a24e/0 | Chasseur céleste du croissant |
| data/text/txt_honor.dtx/1842a24e/1 | Titre d’un novice parmi les / chasseurs célestes qui / transmettent les secrets de / chasse du peuple de Fenrir. |
| data/text/txt_honor.dtx/1842a258/0 | Chasseur céleste de la pleine / lune |
| data/text/txt_honor.dtx/1842a258/1 | Preuve d’un maître parmi les / chasseurs célestes qui / transmettent les secrets de / chasse du peuple de Fenrir. |

## Vérifications

Le test check_release.py 58 compare les 1577 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `58E4DCB2`, SHA-256 `96b62b02de53c6cb7fa7ebb8c4d7db8dcc13973b699fff0a93fd8142272170a8`.
- Patch de 36858 octets, SHA-256 `0b8e1210a1ff3cce371c3cf892c6c2801dd0459d630c5033c302c1f0ee06e23d`.

Manifeste translations/alpha-58.json et rapport reports/build-alpha-58.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
