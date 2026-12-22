# Alpha 10 · Hauteur des dialogues et tutoriel de combat

Le manifeste conserve les 57 identifiants précédents et ajoute six champs. Il contient 45 champs DTX et 18 champs événementiels, soit 63 entrées. Le bloc 11f0e929 comporte ses sept répliques d’introduction et ses onze champs de tutoriel en français.

Les ajouts portent sur la transition « Mais… », le titre de l’esquive, les commandes L ou R et le geste au stylet, la montée sur un géant qui accoste, ses cœurs vulnérables et les dégâts à courte distance.

Certains textes Alpha 08–09 avaient cinq à huit lignes malgré des largeurs sous 200 pixels. Alpha 10 les reformule et limite tous les champs événementiels modifiés à quatre lignes. Ce seuil prudent ne prouve pas le rendu dans toutes les fenêtres.

Le champ optionnel limite_lignes exige un entier strictement positif. Le constructeur compte les lignes FF21 et refuse les dépassements avant d’écrire la sortie. Les anciennes versions restent reproductibles sans cette option. Les octets japonais de toutes les entrées sont vérifiés par brut_hex. Les contrôles hors saut de ligne restent conservés dans leur ordre. La sémantique de FF12 reste non confirmée ; son association à un nom dynamique dans les anciens rapports était hypothétique.

Le test Alpha 10 compare les 63 champs au texte encodé attendu et vérifie chaque champ non modifié. Il confirme la conservation des identifiants Alpha 09, ARM9, ARM7, overlays, FNT, les 1 245 références et la reconstruction déterministe. Un dialogue de cinq lignes et les limites invalides sont rejetés sans sortie créée. Les tests Alpha 01 à 09 passent aussi.

ROM CRC32 8D82DEC2, SHA-256 267b98dea6b1889a7ee044d3a9ae9ca6626a25c4d133018403f6dadbd23e081a. Patch de 5 428 octets, SHA-256 8d9b64a08a8c27a66b4e8f15c89797f77b4b37b7c160755ce925f54dacca95f2. Base JP CRC32 1306A2ED. Le patch décodé reproduit le build.

Le rendu Alpha 10 n’a pas été confirmé par la tentative de capture melonDS. Les nouveaux champs Alpha 06–10 restent à observer. Les observations Alpha 05 couvrent deux invites et une réplique, plus le panneau de caractères. Les polices secondaires, sauvegardes, combats et DeSmuME restent à vérifier.

Les patchs Alpha 08–09 restent des essais historiques avec des textes trop hauts. Utiliser le manifeste Alpha 10 comme base de la suite.
