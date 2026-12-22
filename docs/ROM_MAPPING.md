# Cartographie ROM

Les CSV JP et EN sont dans [reports](../reports/). Les JSON voisins donnent les sections d’en-tête et les entrées d’overlays. Les deux tables `event-dpk-*.json` cartographient les clés, les offsets et les tailles de chaque membre.

| Section JP | Offset ROM | Taille |
| --- | --- | ---: |
| ARM9 | 0x4000 | 268 052 |
| ARM7 | 0x9E000 | 159 528 |
| Table d’overlays ARM9 | 0x45800 | 96 |
| FNT | 0xC5000 | 3 308 |
| FAT | 0xC5E00 | 1 248 |
| Bannière DS | 0xC6400 | À auditer |
| archive DPK des événements textuels | 0x2573800 | 230 784 |
| archive DPK des polices | 0x25B3800 | 82 944 |
| DTX des menus | 0x29E8A00 | 10 038 |

Les numéros FAT 0, 1 et 2 sont les overlays ARM9. L’en-tête indique une table d’overlays ARM7 vide. Les offsets des pointeurs DTX dans l’export JSON sont relatifs au fichier, et ceux des chaînes d’événements au DPK. Ajouter leur début dans le CSV pour obtenir une adresse ROM.
