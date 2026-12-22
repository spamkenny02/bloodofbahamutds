# Progression

| Périmètre mesuré | Identifié | Extrait | FR expérimental | Réinséré | Observé en jeu |
| --- | ---: | ---: | ---: | ---: | ---: |
| Slots DTX dans 16 tables | 4 364 | 4 364 | 1 | 1 | 1 |
| Champs de deux événements | 4 | 4 | 0 | 0 | 0 |

Les slots sont des emplacements indexés. Ils peuvent partager un texte ou contenir des marqueurs. Parmi les DTX, 4 132 slots appartiennent à `data/text` et 232 aux ressources de débogage. Il reste 4 363 slots DTX sans essai français. Le test représente environ 0,023 % des slots DTX. Le taux de couverture du jeu et celui de validation technique globale sont indéterminés.

La détection heuristique signale 744 slots DTX à revoir pour leurs octets de contrôle. Un relevé de suites de kana ou kanjis dans les DTX anglais en signale 108, tous dans les tables de débogage. Les 255 membres événementiels hors échantillon restent à parser. Les textes non indexés et les faux positifs restent à compter. Deux anomalies de rendu intermédiaires ont été reproduites puis corrigées sur la fenêtre d’essai.
