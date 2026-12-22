# Rapport technique · Alpha 01

## Images vérifiées

Les deux ZIP contiennent chacun une image de 64 Mio. L’en-tête des deux images indique CYJJ, fabricant GD et révision 00. Les CRC32, SHA-1 et MD5 du dump japonais correspondent à la fiche No-Intro déchiffrée. Les mêmes trois empreintes de l’image anglaise correspondent à la v1.07 dans la base Libretro. [No-Intro](https://data.spludlow.co.uk/no-intro/no-intro/Nintendo%20-%20Nintendo%20DS%20%28Decrypted%29/Blood%20of%20Bahamut%20%28Japan%29) · [Libretro](https://git.libretro.com/libretro-assets/libretro-database/-/blob/v1.19.0/metadat/hacks/Nintendo%20-%20Nintendo%20DS.dat)

| Empreinte de l’image NDS | JP | EN v1.07 |
| --- | --- | --- |
| CRC32 | 1306A2ED | 6DF95DE4 |
| MD5 | 2fb6b2deee666582a717e11a38e0862f | f951a883d307ea7e0a12aff54971a7a9 |
| SHA-1 | 01d540c9cd250f4f29408962b2062116913aff33 | 7d77c4f200d2942c78386896ab4855c543a19783 |
| SHA-256 | 9346f91a85eee01ea10e4ca807c69740b82f378692da273f27895c06ae750319 | ff5c9f1e02ad7da3b8ba7b320e28edd267c761ff073c60b39c0269851d5ceda5 |

Le ZIP japonais mesure 23 777 951 octets et son SHA-256 vaut `3ecdbb98d6aaf9673954700f9aef28aa81078a05618ad11657bbdaf0027436b5`. Le ZIP anglais mesure 23 792 616 octets et son SHA-256 vaut `5bee3ae5bce747e77b187073228af8f6cf04cf83db0f61f1b3c3e232a5234618`. Les empreintes des archives ont été vérifiées à nouveau après reconstruction.

## Ce que modifie l’anglais

La comparaison par contenu révèle 21 ressources modifiées sur 153 fichiers nommés. 126 fichiers nommés changent d’adresse. Les exécutables ARM9 et ARM7 et les trois overlays sont identiques octet pour octet. Les changements portent sur 14 DTX, les archives de dialogues et de polices, les crédits et trois archives d’interface. Le script d’événement `data/event/event.dpk` est identique. Les textes ordinaires de la v1.07 emploient souvent des lettres latines pleine chasse. La première NFTR est modifiée par le patch anglais tandis que les deux autres membres NFTR correspondent après retrait du décalage d’archive.

Le fil de publication attribue la v1.07 à l’équipe de traduction et fournit son patch. Les instructions historiques de la v1.00 citent un autre CRC source, F3A9C1CD. La présente reconstruction est liée exclusivement à 1306A2ED. La recherche a trouvé le patch v1.07 et la documentation communautaire, sans retrouver de source d’extracteur ou d’éditeur de script de l’équipe. Une adaptation espagnole est annoncée, avec une ROM déjà modifiée comme lien de distribution dans le fil consulté. Cette annonce sert de piste documentaire. [Fil de la v1.07](https://gbatemp.net/threads/released-blood-of-bahamut-english-patch.283764/) · [Fiche GameBrew](https://www.gamebrew.org/wiki/Blood_of_Bahamut) · [Annonce espagnole](https://www.reddit.com/r/nds/comments/1vxm3um/blood_of_bahamut_en_espa%C3%B1ol_lo_he_traducido_yo/)

## Système de fichiers et candidats

La FNT donne 153 chemins. La FAT a 156 entrées, dont trois pour les overlays ARM9. Le dossier local `extracted/nitrofs-jp` peut être généré avec `extract`. Les CSV de cartographie contiennent l’identifiant, les bornes, la taille et le SHA-256 de chaque ressource.

Les 110 fichiers DPK sont la principale famille d’archives. Le conteneur DPK des événements et celui des polices ont un compteur u32 suivi de triplets u32 little-endian (clé, début, taille). Les 257 membres de `event_txt.dpk` s’alignent par clé en JP et EN. Sept sont identiques par empreinte. Les deux membres échantillonnés contiennent des tables internes, des offsets qui changent entre JP et EN et des chaînes directement lisibles. Le sens de certaines colonnes et la découverte automatique des limites de tables restent ouverts. Le bourrage EE observé à la fin de certains membres est exclu des chaînes échantillonnées.

Le repérage a aussi identifié 16 NDC, deux BST, un BSC, un DCG, un NSBTX, un BNR, les fichiers de débogage TXT/CSV et des DPK d’interface. Les signatures visibles « DC » pour NDC et « BTX0 » pour NSBTX servent à localiser ces familles. Le BNR, les crédits et les images d’interface restent des cibles d’audit. Les trois entrées OV9 ont le bit de compression actif. Les textes DTX, la première NFTR et les chaînes de l’échantillon événementiel ont été analysés directement, sans décompression de ces ressources.

## Tables de texte DTX

Deux compteurs u32 donnent le nombre de fiches et le nombre de slots. Chaque fiche occupe huit octets, soit une clé u32, un compteur u8 et un index de premier slot u24. La table de slots contient des offsets u32 relatifs au début du bloc de chaînes. Le catalogue garde la clé, le slot, l’offset du pointeur, les octets bruts, la lecture CP932, la référence anglaise et les champs français. Il attribue les identifiants par chemin, clé et champ lorsque le lien est univoque, et par numéro de slot dans les autres cas. Les seize tables d’index JP/EN correspondent exactement. Les limites en pixels restent ouvertes hors essai.

Les séquences FF suivies d’un octet et les octets de contrôle isolés sont signalés pour revue. Cette détection est exploratoire. La fonction de réinsertion refuse une longueur supérieure à la place d’origine, les débuts partagés ou chevauchants et un changement de la séquence de contrôle. Dans le dialogue testé, **FF 21** est confirmé comme retour à la ligne sur cette fenêtre.

## Reconstruction et caractères

L’essai vise le slot 231 de `data/text/txt_menu.dtx` (FAT 57). L’entrée de pointeur est à 0xBCC dans le fichier, le texte à 0x208E. La traduction expérimentale utilise 124 octets sur 134 et conserve les trois FF 21. Les bornes de la ressource et ses pointeurs restent identiques. La formulation française est un échantillon de rendu, avec « en ligne » comme raccourci provisoire du contexte multijoueur.

L’archive `data/font.dpk` (FAT 3) contient des NFTR d’identifiants 1, 2 et 3. Dans la NFTR 1, les trois glyphes en 2 bpp sont ajoutés en fin de CGLP et CWDH. Les positions antérieures sont conservées. Les entrées CP932 vacantes 825A, 825B et 825C de la table CMAP de type 1 servent respectivement à É, à et é. La valeur de pixel 3 a produit des glyphes invisibles. Le passage à la valeur 2 rend les trois visibles dans la fenêtre testée. Les deux autres NFTR ont conservé leurs données.

L’archive de polices agrandie est écrite à 0x3B2AA00 dans la zone de bourrage uniforme après le dernier fichier de la ROM. La FAT et la taille utilisée à 0x80 sont mises à jour, ainsi que le CRC16 d’en-tête. Les autres ressources gardent leurs positions. Le prototype laisse sur place les anciens octets de l’archive désormais sans entrée FAT. L’image tient toujours dans 64 Mio. La reproduction octet pour octet est testée.

La documentation technique couvre les formats vérifiés dans cette première mission. Le décodage complet des événements, des images et des exécutables, les limites de RAM, les largeurs de toutes les fenêtres et la couverture réelle restent à établir.

## Mise à jour Alpha 02

Voir [EVENT_TEXT.md](EVENT_TEXT.md) pour l’analyse de l’archive entière. Les chiffres d’échantillonnage ci-dessus décrivent l’état historique de l’Alpha 01.

## Mises à jour Alpha 04 et 05

La réinsertion par manifeste et la relocalisation sont documentées dans [ALPHA_04.md](ALPHA_04.md). Les trois polices, les 36 glyphes français et les limites en pixels sont documentés dans [ALPHA_05.md](ALPHA_05.md). Les descriptions précédentes restent le compte rendu historique de la première mission.
