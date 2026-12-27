# Alpha 43 · Titres de missions III

Le manifeste ajoute 52 champs indexés et conserve sans modification les 1052 entrées précédentes. Total : 1104 entrées, soit 989 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_quest.dtx/1816333a/0 | Voyage au purgatoire : le / retour |
| data/text/txt_quest.dtx/18163344/0 | Le géant en fuite |
| data/text/txt_quest.dtx/181636d2/0 | Le corridor creux du temps |
| data/text/txt_quest.dtx/181636dc/0 | Vengeance envers l’être aimé |
| data/text/txt_quest.dtx/181636e6/0 | Mythes des géants : l’épée / des lamentations |
| data/text/txt_quest.dtx/181636f0/0 | Souvenirs de la reine |
| data/text/txt_quest.dtx/181636fa/0 | Les paroles magiques |
| data/text/txt_quest.dtx/18163704/0 | Les artisans, père et fils : / secret 1 |
| data/text/txt_quest.dtx/1816370e/0 | Cent théories sur les cœurs |
| data/text/txt_quest.dtx/18163718/0 | Après le rêve |
| data/text/txt_quest.dtx/18163722/0 | Douleur fantôme |
| data/text/txt_quest.dtx/18163aba/0 | Le monde créé par Bahamut |
| data/text/txt_quest.dtx/18163ac4/0 | La guerre offerte aux dieux |
| data/text/txt_quest.dtx/18163ace/0 | Plus jamais la même erreur |
| data/text/txt_quest.dtx/18163ad8/0 | Les lois de la civilisation |
| data/text/txt_quest.dtx/18163ae2/0 | Aslan… À un ami |
| data/text/txt_quest.dtx/18163aec/0 | Les artisans, père et fils : / secret 2 |
| data/text/txt_quest.dtx/18163af6/0 | Les invocateurs des citadelles |
| data/text/txt_quest.dtx/18163b00/0 | Mythes des géants : le jeu / divin |
| data/text/txt_quest.dtx/18163b0a/0 | L’espoir des invocateurs |
| data/text/txt_quest.dtx/18163b14/0 | Le bras géant qui enfante le / purgatoire |
| data/text/txt_quest.dtx/18163ea2/0 | La légende d’Altair |
| data/text/txt_quest.dtx/18163eac/0 | Là où retourne la vie |
| data/text/txt_quest.dtx/18163eb6/0 | Le grand sommeil |
| data/text/txt_quest.dtx/18163ec0/0 | Les larmes du dragon divin |
| data/text/txt_quest.dtx/18163eca/0 | Le péché des dieux |
| data/text/txt_quest.dtx/18163ed4/0 | Un monde sans toi |
| data/text/txt_quest.dtx/18163ede/0 | Les artisans, père et fils : / dernier secret |
| data/text/txt_quest.dtx/18163ee8/0 | Ce qui change et ce qui / demeure |
| data/text/txt_quest.dtx/18163ef2/0 | Ce truc de Bahamut |
| data/text/txt_quest.dtx/18163efc/0 | Les véritables héritiers du / sang du dragon |
| data/text/txt_quest.dtx/1816428a/0 | Ultime : combat 1 ! |
| data/text/txt_quest.dtx/18164672/0 | Ultime : combat 2 ! |
| data/text/txt_quest.dtx/18164a5a/0 | Ultime : combat 3 ! |
| data/text/txt_quest.dtx/18164e42/0 | Ultime : combat 4 ! |
| data/text/txt_quest.dtx/1816522a/0 | Ultime : combat 5 ! |
| data/text/txt_quest.dtx/18165612/0 | Ultime : combat 6 ! |
| data/text/txt_quest.dtx/181659fa/0 | Ultime : combat 7 ! |
| data/text/txt_quest.dtx/18165de2/0 | Ultime : combat 8 ! |
| data/text/txt_quest.dtx/181661ca/0 | Ultime : combat 9 ! |
| data/text/txt_quest.dtx/181665b2/0 | Ultime : combat 10 ! |
| data/text/txt_quest.dtx/1816699a/0 | Ultime : combat du chaos ! |
| data/text/txt_quest.dtx/18179e32/0 | La menace Oméga |
| data/text/txt_quest.dtx/1817a21a/0 | Abattez la bête immortelle ! |
| data/text/txt_quest.dtx/1817a602/0 | Apaisez le vieux loup / légendaire ! |
| data/text/txt_quest.dtx/1817a9ea/0 | Ordre de vaincre l’illusion |
| data/text/txt_quest.dtx/1817add2/0 | La revanche de Goliath |
| data/text/txt_quest.dtx/1817b1ba/0 | L’assaut du chef des géants / ! |
| data/text/txt_quest.dtx/1817b5a2/0 | Le hurlement du chien des / enfers |
| data/text/txt_quest.dtx/1817b98a/0 | Le brasier d’un autre monde |
| data/text/txt_quest.dtx/1817bd72/0 | Le prince impitoyable de la / nuit |
| data/text/txt_quest.dtx/1817c15a/0 | La zone mortelle du zéro / absolu |

## Vérifications

Le test check_release.py 43 compare les 1104 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `C8D8318C`, SHA-256 `60eab58ea38c0eb6407e6db658c44ab0f60bcee4f69692fe5c9da8c334906b66`.
- Patch de 21987 octets, SHA-256 `3090edc73f5275f6c8d6f82e1ac0868eb1aeaa7988cf189be5bdd6b8f7e9fd5b`.

Manifeste translations/alpha-43.json et rapport reports/build-alpha-43.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
