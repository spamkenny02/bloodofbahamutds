# Alpha 64 · Menus et bestiaire du guide

Le manifeste ajoute 11 champs indexés et conserve sans modification les 1690 entrées précédentes. Total : 1701 entrées, soit 1586 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les objets, six pour les nouvelles pages du guide, conformément au budget de lignes observé dans les sources de ces pages. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_tutorial.dtx/18ad2524/1 | Combattre ne rapporte pas / d’argent. <FF16>Vends tes / matériaux en trop<FF1F> pour en / obtenir. Les stocker sans fin / ne sert à rien, dit l’artisan. |
| data/text/txt_tutorial.dtx/18ad252e/1 | Le fils a inventé la <FF16>loterie<FF1F> / pour délester les riches ! Les / lots sont des invendus / recyclés, mais certains / seraient exceptionnels… |
| data/text/txt_tutorial.dtx/18ad2538/1 | Des témoins secrets admirent / tes exploits et t’accordent / des <FF16>titres<FF1F>. Tes efforts / comptent. Et qui sait ce qui / attend celui qui les réunit / tous ? |
| data/text/txt_tutorial.dtx/18ad2542/1 | Tu es seul dans ce monde : / pour avoir des alliés, / rassemble de vrais amis. Tu / peux néanmoins changer de / personnage, sans en abuser. |
| data/text/txt_tutorial.dtx/18ad254c/1 | Ces tablettes scellent des / géants d’un autre monde. Les / clés seraient aussi <FF16>cachées / dans un autre monde<FF1F>. Reste / attentif aux informations. |
| data/text/txt_tutorial.dtx/18ad2556/1 | En multijoueur, attention : <FF16>1)<FF1F> / si un seul joueur est mis / K.O., toute la mission échoue. / Choisis les missions difficiles / avec prudence. |
| data/text/txt_tutorial.dtx/18ad2560/1 | <FF16>2)<FF1F> Une mission non débloquée / ne compte pas comme réussie. / <FF16>3)<FF1F> Les dégâts de tous les / joueurs sont additionnés pour / calculer le rang. |
| data/text/txt_tutorial.dtx/18ad256a/1 | Les <FF16>petites bêtes<FF1F> sont des / gardiens créés par l’énergie / des géants. Leur couleur / indique l’élément. Elles / éliminent leurs ennemis. |
| data/text/txt_tutorial.dtx/18ad2574/1 | <FF16>Tamas<FF1F> : malgré son air / adorable, cette bête charge / sans pitié. Son absence / totale de réflexion la rend / inquiétante. |
| data/text/txt_tutorial.dtx/18ad257e/1 | <FF16>Kira-Tamas<FF1F> : bête brillante / et rarissime, au regard plus / mauvais que Tamas. La / vaincre semble promettre / quelque chose de bon. |
| data/text/txt_tutorial.dtx/18ad2588/1 | <FF16>Dashval<FF1F> : sa charge fait / très mal, mais il ne sait que / foncer droit. Toujours tourné / vers l’avant, quel courage ! |

## Vérifications

Le test check_release.py 64 compare les 1701 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `32CC2CB1`, SHA-256 `0038e53588485719a2c0ee4c4d51f4e9ce393da73790b57e8be8cde86fbea474`.
- Patch de 42826 octets, SHA-256 `695127c840b228e53e81a70068c3cb0fc102183fd599e76c851676ee8850bc78`.

Manifeste translations/alpha-64.json et rapport reports/build-alpha-64.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
