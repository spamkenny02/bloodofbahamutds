# Alpha 03 · Liens script–texte et première réinsertion d’un événement

## Références vérifiées

Dans les 257 membres de `data/event/event.dpk`, le mot à 0x40 vaut 20060816, les compteurs commencent à 0x44 et les bornes des six sections commencent à 0x60. Les tailles de fiches observées sont 12, 12, 68, 12, 12 et 68 octets. Le septième compteur à 0x5C est le nombre de fiches du membre compagnon de `event_txt.dpk`.

La première section regroupe des intervalles de la deuxième. La deuxième, identique au préfixe de la banque de texte, sélectionne des intervalles de la troisième. Le premier mot de chaque fiche de la troisième section identifie une commande. Les commandes de valeur 0x10 portent l’identifiant du message à +0x04 et les deux métadonnées correspondantes à +0x24 et +0x28. Chaque message a exactement une commande correspondante dans sa banque, avec les deux valeurs identiques. Leur fonction dans la présentation reste à établir. Le script EN v1.07 est identique au script JP.

`event-script-refs.json` associe l’ID de chaque champ à sa commande, son groupe, l’étiquette d’index, l’adresse ROM et les arguments opaques. La commande de la phrase testée est dans le membre `11f0e929`, groupe 1, étiquette 182, message 2 et commande 19 en indexation à partir de zéro. Le champ B fournit la réplique dans cette scène. La portée du champ A reste à vérifier dans une scène où il est renseigné.

## Sonde en jeu

La chaîne du message 2 passe de 30 à 80 octets. FF11 et FF1F sont conservés et FF21 provoque le nouveau retour à la ligne. Les pointeurs suivants sont recalculés. La banque grandit de 64 octets avec son bourrage et l’archive est relocalisée dans la zone libre. Le script, le champ A et les 256 autres banques restent identiques par contenu.

Dans melonDS 1.1, une nouvelle partie avec les noms par défaut mène à l’introduction. « Jadis, les continents / se sont effacés. » apparaît sur deux lignes, avec l’accent. En touchant l’indicateur de suite, la réplique japonaise suivante s’affiche. On observe aussi la mise en évidence jaune du terme encadré par FF16 et FF1F. La sémantique complète de ces codes mérite une vérification isolée.

## Ressources hors dialogues

- `data/text/credit.bst` comporte 394 fiches de 0x210 octets après un compteur u32. Chaque fiche porte quatre u32 de métadonnées et deux zones de 0x100 octets terminées par NUL. L’extraction donne 280 champs non vides JP contre 281 EN. Deux zones EN contiennent des octets résiduels après la terminaison. Le catalogue les signale. Les alignements EN par emplacement donnent un repère technique, les crédits de l’équipe anglaise ayant remplacé certaines entrées.
- La bannière ROM version 1 à 0xC6400 correspond à `etc/sumicon.bnr` et est identique en JP et EN. Ses six champs UTF‑16LE portent le même titre.
- Parmi les trois archives d’interface modifiées par la v1.07, 12 des 14 membres diffèrent. Douze membres sont de type NARC et deux sont des flux LZ10 vérifiés donnant des données RGCN. L’export recense les signatures, tailles et offsets. L’identification du texte dessiné dans ces images reste ouverte.
- Les sous-formats graphiques, les chaînes dans les exécutables et les overlays et les crédits graphiques restent à auditer. Aucun taux de couverture du jeu n’est déduit de ces résultats.

## Reproduire

Depuis la racine du dossier, avec le ZIP japonais ou le fichier NDS décompressé, et un nom de sortie libre.

```powershell
python tools/event_probe.py jp.nds translations/essai.txt translations/sonde-evenement.txt build/fr-alpha-03.nds
python tests/check_alpha03.py jp.nds en.nds build/fr-alpha-03.nds
```

Le patch xdelta3 Alpha 03 se pose sur la ROM japonaise décompressée, CRC32 `1306A2ED`.

```powershell
xdelta3 -d -s jp.nds patches/bahamut-fr-alpha-03.xdelta build/fr-alpha-03.nds
```

- ROM reconstruite et patch décodé, SHA-256 `25e487d66bceb96dda898ffe0c30b44236c94204f8ee4b5dd049a54cfbb13c34`, CRC32 `895B007F`.
- Patch de 2 513 octets, SHA-256 `3c9680fb472ef875787d7eb62af2117a62b49aefe82bcfb145411697300eb46a`.
