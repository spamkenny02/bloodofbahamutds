# Alpha 04 · Réinsertion depuis un manifeste

## Editer

Créer un fichier UTF‑8 avec `schema: 1` et une liste `edits`. Chaque entrée contient les champs `id` et `fr`. Copier l’identifiant du catalogue DTX ou événementiel. Un champ optionnel `brut_hex` vérifie que le texte source correspond toujours au catalogue utilisé.

Les retours à la ligne du texte français deviennent `<FF21>`. Les autres codes d’origine doivent figurer dans le même ordre. Par exemple, `<FF11>Texte<FF1F>` conserve les deux codes autour de la phrase. Le constructeur refuse les identifiants inconnus ou dupliqués, les caractères non pris en charge, les substitutions de contrôles et les sorties qui existent déjà. Seuls É, à et é sont intégrés comme caractères accentués à ce stade. Les largeurs d’affichage restent à mesurer par fenêtre.

## Reconstruire

Le DTX conserve le bloc de chaînes d’origine. Un texte modifié est ajouté et seul son slot est repointé. Une autre entrée qui pointe déjà sur la même chaîne ou sur un suffixe reste valide. Les modifications identiques de deux slots qui partageaient le même offset réutilisent le même nouvel offset.

Dans une banque événementielle modifiée, les champs sont réécrits dans leur ordre physique, les offsets repointés et le bloc réaligné à 16 octets. L’outil revalide les liens avec `event.dpk`. Il conserve les tables opaques et le contenu des banques intactes. Les ressources NitroFS qui grandissent sont relocalisées dans la fin de ROM vérifiée et alignées à 0x200. La FAT et le CRC16 d’en-tête sont actualisés.

Le manifeste vide donne une image strictement identique à la base. Le générateur xdelta3 décode ensuite son propre patch et compare tous les octets à l’image reconstruite avant de rendre le patch.

## Résultats

| Fenêtre | Octets JP | Octets FR | Résultat dans melonDS 1.1 |
| --- | ---: | ---: | --- |
| Invite de saisie du nom | 134 | 144 | Quatre lignes lisibles, accents visibles, puis ouverture du clavier. |
| Première réplique de l’introduction | 30 | 80 | Deux lignes lisibles, accent visible, puis affichage de la réplique japonaise suivante. |

Les deux observations proviennent d’une même nouvelle partie. Les tests hors jeu couvrent la reconstruction déterministe, les alias DTX, le rejet des contrôles modifiés et la vérification des 1 245 références aux scripts. Les essais Alpha 01 à 03 passent à nouveau. Le patch réappliqué donne le même SHA-256 que l’image observée.

- ROM d’essai, CRC32 `0686D098`, SHA-256 `b209757e64efa4f6f7aba0bb09ec70c660945c0d36cc82a7ab0d919fdf95782e`.
- Patch xdelta3 de 2 521 octets, SHA-256 `ce3d937017b763829dbab8aa88b1eaa0af4d7596449c5e2126b3178e8c5e91dd`.

L’essai couvre la saisie des noms et le début de l’introduction. La compatibilité des sauvegardes internes, les limites de RAM au-delà de ces tailles et la prise en charge complète des caractères français restent à valider.
