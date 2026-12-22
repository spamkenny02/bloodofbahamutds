# Extraction des événements · Alpha 02

La commande `survey` écrit `event-text.json`, `event-layout.json` et `event-summary.json`, en plus du catalogue DTX. Sept membres sont vides. Les 250 autres contiennent 1 245 fiches et 2 490 champs dans chacune des versions. Ils s’alignent par clé DPK et identifiant de fiche. Les deux valeurs de métadonnées et le préfixe d’index de chaque membre concordent entre les deux bases analysées.

## Structure vérifiée

- Le membre débute par une suite de triplets u32 little-endian. Le deuxième mot cumule le troisième mot des triplets précédents. Le premier mot peut diminuer. Le sens métier de ces mots reste à confirmer dans le script.
- Viennent ensuite des fiches de cinq u32 little-endian. Le premier est l’identifiant de fiche, les deux suivants sont des offsets relatifs au début du bloc de chaînes et les deux derniers restent opaques.
- Le bloc de chaînes se termine par un bourrage EE de zéro à quinze octets. Les champs sont terminés par 00 00. Deux champs vides EN du membre `124c864a` ont quatre zéros. L’export les représente avec deux zéros supplémentaires, ce qui conserve exactement les octets de leur intervalle.
- Le parseur exige un seul découpage compatible avec les pointeurs et les terminaisons sur l’ensemble du bloc. Il signale les clés dupliquées et les différences de structure JP/EN.

Chaque ID garde la forme `data/event/event_txt.dpk/<clé hex>/<identifiant décimal>/<slot>`. Les offsets de chaîne et de pointeur sont relatifs au DPK. Pour obtenir l’offset ROM, ajouter le début du DPK donné par le CSV NitroFS de la version concernée. Les champs A et B restent nommés d’après leur position. Les observations suggèrent que A peut porter des noms, marqueurs ou espaces et que B porte généralement la réplique. Le sens exact doit être vérifié en jeu.

Le texte affiché dans le JSON emploie la lecture CP932 avec marqueurs visibles tels que `<FF21>`. Les octets de chaque champ, les codes candidats et le remplissage sont également exportés. La sémantique des codes ailleurs que dans la fenêtre Alpha 01 reste à vérifier.

## Audit

Une seconde lecture reconstruite depuis les exports a reproduit la table et le bloc de chaînes, bourrage compris, des 514 banques JP/EN. Elle recoupe par ailleurs les clés DPK avec celles de l’archive de scripts `event.dpk`. Un essai avec un pointeur hors limites vérifie le rejet des données corrompues. Les quatre identifiants de l’échantillon Alpha 01 sont conservés.

Le filtre détecte 182 champs A anglais contenant une suite d’au moins deux kana ou kanjis. Aucun champ B n’a déclenché ce filtre. Les noms et éléments internes peuvent expliquer une partie des résultats. Les 270 champs B dont la séquence de marqueurs FF diffère entre JP et EN exigent de préserver les codes du japonais et de déterminer lesquels pilotent simplement la mise en page. Les 1 164 champs identiques entre JP et EN ne constituent pas une mesure de traduction.

Les 2 490 champs correspondent aux deux colonnes de fiches. Le total inclut les marqueurs et espaces. La couverture du texte hors archive reste indéterminée.
