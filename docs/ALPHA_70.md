# Alpha 70 · Armes à feu avancées

Le manifeste ajoute 32 champs indexés et conserve sans modification les 1839 entrées précédentes. Total : 1871 entrées, soit 1756 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f61910/0 | Ofenrohr |
| data/text/txt_item.dtx/17f61910/1 | Un bazooka de foudre utilisé / par les pirates du ciel / d’autrefois. |
| data/text/txt_item.dtx/17f618a2/0 | Vif-argent |
| data/text/txt_item.dtx/17f618a2/1 | Une arme mécanique sertie de / minerai de glace, qui émet des / ondes glaciales. |
| data/text/txt_item.dtx/17f619ce/0 | Ogive |
| data/text/txt_item.dtx/17f619ce/1 | Une arme de glace de pointe / qui gèle même l’humidité / invisible. |
| data/text/txt_item.dtx/17f618ac/0 | Skybolt |
| data/text/txt_item.dtx/17f618ac/1 | Une arme mécanique sertie de / minerai électrique, qui lance / des éclairs. |
| data/text/txt_item.dtx/17f619e2/0 | Maverick |
| data/text/txt_item.dtx/17f619e2/1 | Une arme de ténèbres de / pointe, telle une comète qui / brille dans la nuit. |
| data/text/txt_item.dtx/17f619c4/0 | Lance-grenades |
| data/text/txt_item.dtx/17f619c4/1 | Une arme de feu de pointe / qui consume jusqu’aux / poussières de l’air. |
| data/text/txt_item.dtx/17f618b6/0 | Revolver type 94 |
| data/text/txt_item.dtx/17f618b6/1 | Une arme mécanique sertie / d’orbes maudits, qui tire des / traits de ténèbres. |
| data/text/txt_item.dtx/17f61898/0 | Taureau furieux |
| data/text/txt_item.dtx/17f61898/1 | Une arme mécanique sertie de / minerai de feu, qui émet des / vagues de chaleur. |
| data/text/txt_item.dtx/17f6188e/0 | Revolver MK23 |
| data/text/txt_item.dtx/17f6188e/1 | Une arme mécanique / spécialement modifiée pour / accroître sa puissance / destructrice. |
| data/text/txt_item.dtx/17f619ba/0 | Cœur de lion |
| data/text/txt_item.dtx/17f619ba/1 | Une arme de pointe dont la / détonation évoque le / rugissement d’un lion. |
| data/text/txt_item.dtx/17f618ca/0 | Anaconda |
| data/text/txt_item.dtx/17f618ca/1 | Une arme de combat à / projectiles de feu, inspirée du / volcan d’Ifrit. |
| data/text/txt_item.dtx/17f618d4/0 | Crossray |
| data/text/txt_item.dtx/17f618d4/1 | Une arme de combat aux / ondes glaciales, modifiée par / un passionné de Shiva. |
| data/text/txt_item.dtx/17f618de/0 | El Dorado |
| data/text/txt_item.dtx/17f618de/1 | Une arme de combat de / foudre recréée d’après les / écrits de Fenrir. |
| data/text/txt_item.dtx/17f619d8/0 | Seekbat |
| data/text/txt_item.dtx/17f619d8/1 | Une arme de foudre de / pointe qui répand des ondes / électromagnétiques alentour. |
| data/text/txt_item.dtx/17f618c0/0 | Obusier d’assaut type 43 |
| data/text/txt_item.dtx/17f618c0/1 | Une arme de combat dont les / obus produisent des explosions / saisissantes. |
| data/text/txt_item.dtx/17f618e8/0 | Tokarev |
| data/text/txt_item.dtx/17f618e8/1 | Une arme de combat de / ténèbres qui se vend à prix / d’or dans la pègre. |

## Vérifications

Le test check_release.py 70 compare les 1871 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `57A44880`, SHA-256 `6be1edc368b5ee680dc2367ccad0775a1062f6cdfc674b4881c157ca209871aa`.
- Patch de 47741 octets, SHA-256 `248fb0620dfbdf2c27e5d6ca0be859a0b136ec545ab4698300d4af4ee2db4798`.

Manifeste translations/alpha-70.json et rapport reports/build-alpha-70.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.

Alpha 70 reste une traduction partielle de 1 871 champs. Le catalogue compte 3 289 textes encore à traduire, 835 champs vides ou espaces, 725 contrôles seuls, 730 cellules du clavier japonais conservées et 192 champs de crédits encore à revoir. Les 6 458 entrées initiales ne sont pas toutes traduites. Voir TRADUCTION_EN_LOT.md pour les commandes et les limites de couverture. La jouabilité de bout en bout n’est pas validée. Les textes narratifs au-delà du premier bloc, les images, les crédits et les ressources non indexées restent à traiter.
