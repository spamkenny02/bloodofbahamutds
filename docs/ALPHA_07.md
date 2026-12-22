# Alpha 07 · Parcours de mission

Le manifeste cumulatif garde les 26 entrées Alpha 05 et 06, puis ajoute 20 textes DTX autour de la sélection, du lancement, de la pause, de l’abandon et du bilan de mission. Les nouveaux champs comportent des empreintes `brut_hex` qui lient leur traduction aux octets japonais identifiés.

La consigne « Appuie sur START / pour lancer la mission. » est répartie sur deux lignes, mesurées à 117 et 142 pixels. Les deux confirmations de lancement et d’abandon préservent leur code FF21 et ajoutent un saut de ligne explicite avant la question. Les autres largeurs sont calculées dans le rapport du constructeur. Les limites de fenêtre ne sont pas encore établies et les écrans concernés restent à observer en melonDS.

Le manifeste complet se trouve dans [translations/alpha-07.json](../translations/alpha-07.json). Le test reproductible est `python tests/check_alpha07.py jp.nds build/fr-alpha-07.nds`.

| Mesure | Résultat |
| --- | ---: |
| Textes cumulés | 46 |
| Nouveaux textes Alpha 07 | 20 |
| Ressources modifiées | menu DTX, polices DPK, événements DPK |
| CRC32 ROM | `615A7028` |
| SHA-256 ROM | `3151e810da754419ca773576a517529f4e4e1709880de02af2c7d80770bfdae2` |
| Taille du patch | 4 483 octets |
| SHA-256 patch | `e9ae6cfcaa5899a6906423b15ec9943e7a242d41b450e30a5bc8c026d1b574a3` |

La reconstruction déterministe et le décodage du patch sont vérifiés. Les tests Alpha 01 à 06 restent inchangés et passent. L’observation en jeu Alpha 05 ne couvre pas encore les écrans de mission, de pause ou de résultat ajoutés ici.
