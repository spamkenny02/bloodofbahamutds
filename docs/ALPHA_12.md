# Alpha 12 · Boutique et synthèse

Le manifeste cumulatif conserve exactement les 78 entrées Alpha 11 et ajoute 16 champs DTX. Il compte 76 champs DTX et 18 champs événementiels, soit 94 entrées. Les sources japonaises sont contrôlées par brut_hex ; les codes hors saut de ligne sont préservés.

Les ajouts traduisent Synthèse, Loterie, Vendre, leurs descriptions, le choix d’un objet à créer, la confirmation, le niveau insuffisant, l’impossibilité d’équiper, la répétition de création, l’équipement du résultat, le choix d’un billet, l’historique et le choix d’un objet à vendre. La référence japonaise garde la priorité sur l’anglais.

Le long texte d’aide multipage avec FF20, le message concaténé d’obtention et l’annulation complexe consommant un équipement restent en japonais : leur mise en page ou leur assemblage nécessitent davantage de contexte. Ils ne sont pas comptés comme traduits.

## Contrôles automatiques

Chaque ajout possède ses octets japonais sources, une limite prudente de 195 pixels et quatre lignes maximum. Les lignes calculées mesurent de 44 à 176 pixels. Ces seuils ne constituent pas une mesure des dimensions réelles de toutes les fenêtres.

Le test compare les 94 champs encodés et tous les champs non modifiés, vérifie la conservation exacte du manifeste Alpha 11, les exécutables, les tables d’overlays, la FNT et les 1 245 références de script. Il reproduit le build octet pour octet et vérifie le rejet des dialogues trop hauts et des limites invalides. Le test Alpha 11 passe également. Le patch xdelta3 est décodé et comparé à la reconstruction.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `9997BAA1`, SHA-256 `51a9953fe7011a323a346f57e54c563cd21569190079a12a5c0be2b60444d816`.
- Patch de 5 993 octets, SHA-256 `3c7d9755b03a80f0e87add55ab4a8d50f96791e98663030ce48509aa1a49995c`.

Manifeste translations/alpha-12.json, rapport reports/build-alpha-12.json, test python tests/check_alpha12.py jp.nds build/fr-alpha-12.nds.

Aucun test en émulateur effectué pour Alpha 12, conformément à la demande du mainteneur. La fiche TEST_MANUEL_ALPHA_12.md liste les écrans à vérifier.
