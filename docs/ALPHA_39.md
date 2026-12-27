# Alpha 39 · Compagnons et début du récit

Le manifeste ajoute 21 champs indexés et conserve sans modification les 912 entrées précédentes. Total : 933 entrées, soit 827 champs DTX, 39 champs événementiels et 67 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/event/event_txt.dpk/11f0e92a/19/1 | Argh… On ne compte même / pas à ses yeux… ! |
| data/event/event_txt.dpk/11f0e92a/20/1 | <FF11>Un combat insensé / que nul n’osait livrer. / Pourtant, ils prirent les / armes.<FF1F> |
| data/event/event_txt.dpk/11f0e92a/21/1 | <FF11>Vaincre les géants… / Sept compagnons venus / d’horizons différents, / unis par ce seul espoir.<FF1F> |
| data/event/event_txt.dpk/11f0e92a/22/1 | Rendormir les géants / et rendre à chacun sa patrie. |
| data/event/event_txt.dpk/11f0e92a/23/1 | … J’ai besoin de votre aide. |
| data/event/event_txt.dpk/11f0e92a/24/1 | Ça me va. Ils ne feront plus / ce qu’ils veulent chez nous. |
| data/event/event_txt.dpk/11f0e92a/25/1 | Pour toutes les souffrances, / il mérite un bon coup… |
| data/event/event_txt.dpk/11f0e92a/26/1 | Non, plutôt une centaine / pour lui faire comprendre ! |
| data/event/event_txt.dpk/11f0e92a/27/1 | Quelle vaillante jeune fille ! / Voilà qui est rassurant. |
| data/event/event_txt.dpk/11f0e92a/28/1 | Nos aïeux bâtirent ce pays / en défiant les géants.<FF20>Je vous aiderai. Ma sagesse / et ma force valent les / vôtres. |
| data/event/event_txt.dpk/11f0e92a/29/1 | ………… |
| data/event/event_txt.dpk/11f0e92a/30/1 | N’importe quoi. |
| data/event/event_txt.dpk/11f0e92a/31/1 | Vous pensez vraiment / pouvoir gagner, hein ? |
| data/event/event_txt.dpk/11f0e92a/32/1 | Tiens, tu doutes de toi ? / Alors pourquoi ne pas fuir ? |
| data/event/event_txt.dpk/11f0e92a/33/1 | … Je ne vais pas fuir. |
| data/event/event_txt.dpk/11f0e92a/34/1 | Moi, je suis venu mourir. |
| data/event/event_txt.dpk/11f0e92a/35/1 | … Qu’est-ce que tu racontes / ? |
| data/event/event_txt.dpk/11f0e92a/36/1 | Hé, attends un peu ! |
| data/event/event_txt.dpk/11f0e92a/37/1 | Laisse-le. Ce ne sont pas / les yeux d’un homme / qui souhaite mourir. |
| data/event/event_txt.dpk/11f0e92a/38/1 | Oh ! Vous n’en faites tous / qu’à votre tête ! |
| data/event/event_txt.dpk/11f0e92a/39/1 | <FF53><FF30><FF30><FF30><FF30><FF30><FF30> ! / Ils vont nous devancer !<FF20>Tu as choisi le nom / de notre unité ? |

## Vérifications

Le test check_release.py 39 compare les 933 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `B3946740`, SHA-256 `fc962b989bc7644ef44195085a8099d7b30a59036a581dce2bffefd4ed0100ca`.
- Patch de 18236 octets, SHA-256 `8bcc2068e7e510a2bdab9c3c5ae00c6d3395c396f75f457bc6b13f7d70006dca`.

Manifeste translations/alpha-39.json et rapport reports/build-alpha-39.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
