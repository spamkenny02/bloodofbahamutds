# Alpha 59 · Aide aux commandes et éléments

Le manifeste ajoute 16 champs indexés et conserve sans modification les 1577 entrées précédentes. Total : 1593 entrées, soit 1478 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_tutorial.dtx/18ad23d0/1 | Utilise la croix ou le stylet. / Sur l’écran tactile, <FF16>maintiens / le contact<FF1F> pour avancer dans / cette direction. |
| data/text/txt_tutorial.dtx/18ad23da/1 | Touche la cible au stylet. / Selon la distance, le jeu / <FF16>alterne seul<FF1F> entre attaque à / distance et corps à corps. |
| data/text/txt_tutorial.dtx/18ad23e4/1 | Appuie sur L ou R, ou frotte / l’écran d’un aller-retour pour / faire une <FF16>esquive rapide<FF1F> et / éviter les coups du géant. |
| data/text/txt_tutorial.dtx/18ad23ee/1 | Pour tenir le stylet à gauche, / déplace-toi aussi avec <FF16>A, B, / X et Y<FF1F>. Aucun réglage à / changer : gare aux erreurs ! |
| data/text/txt_tutorial.dtx/18ad23f8/1 | Avant le combat, assigne les / compétences voulues dans / leur menu. Tu peux en / préparer <FF16>trois au maximum<FF1F>. |
| data/text/txt_tutorial.dtx/18ad2402/1 | Une icône carrée désigne une / compétence ciblée. Choisis-la, / puis <FF16>touche l’ennemi<FF1F> pour / l’activer. |
| data/text/txt_tutorial.dtx/18ad240c/1 | Une icône ovale concerne le / lanceur. Choisis-la, puis / <FF16>touche encore l’icône<FF1F> pour / activer la compétence. |
| data/text/txt_tutorial.dtx/18ad2416/1 | Touche le bouton <FF16>Annuler<FF1F> en / bas à droite pour retirer la / sélection. Sans attaque / normale, vérifie les icônes. |
| data/text/txt_tutorial.dtx/18ad2420/1 | Tu peux <FF16>bouger pendant / l’incantation<FF1F> pour l’annuler. / Inversement, tu ne peux pas / incanter en te déplaçant. |
| data/text/txt_tutorial.dtx/18ad242a/1 | L’icône indique l’élément : / <FF16>couleur<FF1F> : élément associé ; / <FF16>blanc<FF1F> : attaque neutre ; / <FF16>incolore<FF1F> : élément de l’arme. |
| data/text/txt_tutorial.dtx/18ad2434/1 | Apprends et améliore dans le / menu des compétences. Il faut / trois sortes de <FF16>fragments de / compétence<FF1F>. |
| data/text/txt_tutorial.dtx/18ad243e/1 | Il existe quatre éléments : / <FF16>feu<FF1F>, rouge ; <FF16>glace<FF1F>, bleu clair / ; <FF16>foudre<FF1F>, violet ; <FF16>ténèbres<FF1F>, / noir. |
| data/text/txt_tutorial.dtx/18ad2448/1 | Il existe aussi le <FF16>neutre<FF1F>, / insensible aux influences des / éléments. |
| data/text/txt_tutorial.dtx/18ad2452/1 | La <FF16>résistance<FF1F> de la cible / modifie les dégâts / élémentaires. Ton armure / détermine ta résistance. |
| data/text/txt_tutorial.dtx/18ad245c/1 | Les attaques élémentaires / infligent des <FF16>altérations<FF1F> via / les <FF16>dégâts spéciaux<FF1F>. L’effet / varie selon le géant visé. |
| data/text/txt_tutorial.dtx/18ad2461/1 | Certaines armures et cœurs / <FF16>résistent presque à tout<FF1F> sauf / à un élément précis. Essaie / d’autres éléments. |

## Vérifications

Le test check_release.py 59 compare les 1593 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `A6C3144B`, SHA-256 `24cb7c3378ba63779069301662291d6717c4ad7987cd71416f84fc948ecd81be`.
- Patch de 37996 octets, SHA-256 `146576bfb8433d334c83053a9578a68110c12c98240c6abf3c09ca5126fff776`.

Manifeste translations/alpha-59.json et rapport reports/build-alpha-59.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
