# Alpha 121 — Crédits relus et corrections

## Ce qui a été terminé

- Les **192 crédits restants ont été relus** : **188 entrées conservées exactement** et **quatre phrases traduites**. Aucun crédit ne reste au statut « à revoir » dans le catalogue. Le rendu du générique reste à vérifier en jeu.
- Les **76 intitulés déjà traduits** ont été parcourus ; **huit fonctions sont plus précises**, notamment service client, centre d’information et marketing international.
- Les **82 objets restants de la passe Alpha 120 ont été relus depuis le japonais**, soit **164 champs**. Les noms identifient de nouveau Gladion, Vanargand, Belzébuth, Durga et Chaos-Bahamut, avec une seule ligne par nom. Les descriptions tiennent dans un budget de quatre lignes.
- Corrections ciblées dans les descriptions de géants, missions et aide boutique : « renfermant » corrompu par une substitution, contractions fautives, livres nombreux plutôt que gigantesques, distinction entre enfer et purgatoire, parent et enfant plutôt que couple marié, « loterie », et autres contresens.

Le manifeste change **198 entrées**, dont **188 changements de texte** ; les autres ajustements concernent les budgets d’affichage. Il ajoute seulement **quatre nouvelles traductions** : les noms relus conservés ne gonflent pas le décompte.

## Décompte exact

| Statut | Nombre |
| --- | ---: |
| Entrées renseignées en français | 5 164 |
| Crédits relus et conservés | 188 |
| Champs vides ou espaces | 835 |
| Contrôles seuls conservés | 725 |
| Cellules du clavier japonais conservées | 730 |
| **Total du catalogue** | **7 642** |

Il ne reste aucun champ au statut « à traduire » ou « crédit non traduit à revoir » dans ce catalogue. Cela ne signifie pas que le jeu est finalisé : 188 attributions sont volontairement conservées, les brouillons ne sont pas tous relus et le texte dessiné n’est pas couvert par le catalogue.

## Ce qui manque encore

1. **Relecture complète des autres brouillons.** Sur les 2 397 entrées de la passe Alpha 120, les 164 champs d’objets sont entièrement repris ici. Les 2 233 autres restent dans la file de relecture, même si plusieurs ont reçu une correction ciblée dans cette version.
2. **Mise en page et usages en jeu.** 327 champs de cette passe comportent encore au moins une page de plus de quatre lignes ; 209 ont une expansion dynamique dont la largeur est inconnue. Ce sont des points à vérifier, pas un nombre de débordements confirmés. Les budgets calculés ne prouvent pas la taille réelle des fenêtres.
3. **Images.** 12 membres graphiques diffèrent entre les bases JP et EN et restent des priorités d’inspection. Leur différence ne suffit pas à conclure qu’ils contiennent tous du texte. Aucune localisation graphique française n’est intégrée ici.
4. **Clavier.** Les 730 cellules japonaises sont conservées ; aucun clavier latin français n’est intégré.
5. **Exécutables et essais complets.** Six occurrences de deux messages de diagnostic probables sont repérées dans les overlays. Leur affichage au joueur n’est pas confirmé. Sauvegardes, combats, multijoueur, polices secondaires et parcours de bout en bout restent à vérifier.

La bannière contient déjà le titre latin « BLOOD of BAHAMUT » et la marque SQUARE ENIX dans ses six langues : ils sont conservés. Les 218 104 candidats de l’ancien scan brut comprennent des faux positifs et ne doivent pas être présentés comme autant de textes manquants.

## Validation et utilisation

Tests réussis : comparaison des textes attendus et champs non modifiés avec les ROMs, journal exact des corrections, contrôles et 1 245 références de scripts préservés, sections exécutables et FNT identiques, reconstruction déterministe, aller-retour du catalogue complet, décisions de relecture verrouillées aux sources et patch réappliqué identique. Le test du catalogue Alpha 120 passe aussi avec les outils mis à jour.

**Aucun test en émulateur effectué.** Cette version reste expérimentale et ne constitue pas une traduction entièrement relue et jouable de bout en bout.

- Base JP CYJJ révision 00 : CRC32 `1306A2ED`.
- Résultat Alpha 121 : CRC32 `72037C81` ; SHA-256 `1508a54d2daac3843edb8f71d80ea53d7389bfa53d38f94fb39df81b4a98ca6f`.
- Patch : 200534 octets ; SHA-256 `0471f790347ef12aff0a77299509a4e92a2eca8a91213cd76ed7dbf5312994ac`.

```powershell
xdelta3 -d -s jp.nds patches/bahamut-fr-alpha-121.xdelta fr-alpha-121.nds
python tests/check_release.py 121 jp.nds fr-alpha-121.nds
python tests/check_alpha121_review.py jp.nds en.nds fr-alpha-121.nds
python tests/check_workspace.py jp.nds en.nds fr-alpha-121.nds 121
```

[Détail des 192 crédits](CREDITS_RELECTURE_ALPHA_121.md) · [Corrections](../reports/corrections-alpha-121.json) · [Reste à faire](../reports/reste-a-faire-alpha-121.json) · [Manifeste](../translations/alpha-121.json)

## Correctif du conteneur Xdelta

Le patch initial utilisait le compresseur secondaire LZMA, refusé par certaines interfaces Xdelta avec « unknown secondary compressor ID ». Le fichier courant est régénéré sans compression secondaire et sans en-tête applicatif (`-S none -A`). Il contient les mêmes modifications et reconstruit exactement la même ROM, SHA-256 inchangé. Le tag historique alpha-121 conserve le paquet initial ; utiliser le patch de main ou du tag alpha-121-compatible. Le nouveau conteneur a été décodé avec xdelta3 3.0.11 ; aucun essai direct dans l’interface ayant affiché l’erreur n’a été effectué.
