# Alpha 06 · Premiers libellés d’interface

Cette version cumulative conserve les deux invites de nom et la réplique d’introduction Alpha 05, puis ajoute 23 libellés DTX associés aux menus, aux missions, aux statistiques et à l’équipement. Elle conserve le profil de police française complète.

Les 23 nouveaux identifiants et empreintes `brut_hex` vérifient les octets japonais à la reconstruction. Le texte japonais et les libellés anglais v1.07 ont servi de références pour rédiger le français. Le japonais reste la source. Le glossaire consigne les choix provisoires. Les largeurs des lignes sont calculées depuis les métriques NFTR. Aucune limite d’écran confirmée n’est attribuée à ces champs et les écrans concernés restent à tester dans le jeu.

Le manifeste complet est [translations/alpha-06.json](../translations/alpha-06.json). Son test est reproductible avec `python tests/check_alpha06.py jp.nds build/fr-alpha-06.nds`.

## Résultats techniques

Le test passe sur les 26 entrées cumulées. Il confirme la validité des 23 empreintes JP, la modification des ressources DTX menu, événementielle et police, l’extension des trois NFTR, les largeurs mesurables, puis la reproduction octet pour octet du build. Les contrôles Alpha 01 à 05 passent également.

Le patch xdelta3 est encodé et décodé. Sa sortie correspond à l’image produite par le manifeste.

- ROM JP CRC32 `1306A2ED`, SHA-256 `9346f91a85eee01ea10e4ca807c69740b82f378692da273f27895c06ae750319`.
- ROM Alpha 06 CRC32 `32B4A7C1`, SHA-256 `c155a582bafcd213cc2952e966f36e0b25bba517691d06edc58a8f9c505626f7`.
- Patch xdelta3 de 4 115 octets, SHA-256 `e09c7bccbdda9750bb77679bf0f2328ec4294d531e012a75c22b641d993b02ea`.

La validation en émulateur héritée d’Alpha 05 couvre les invitations, les caractères et le début de l’introduction. Elle ne couvre pas les écrans des 23 nouveaux libellés, les combats ni les sauvegardes.
