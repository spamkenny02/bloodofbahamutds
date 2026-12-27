# Alpha 134 — Correction de superposition sur `11f0e92a/28/1`

## Problème observé

Dans MelonDS (Alpha 121 et Alpha 133), la page 2 après `<FF20>` de `data/event/event_txt.dpk/11f0e92a/28/1` s’affichait décalée d’une ligne vers le haut (dans le cartouche supérieur) et recouvrait la page 1. L’inspection du script événementiel `data/event/event.dpk` (`cmd 136`) a montré une commande `0x10` normale et identique aux répliques voisines.

## Correctif appliqué

La réplique est regroupée sur **une seule page de 3 lignes courtes** sans `<FF20>` :

```text
Nos aïeux ont défié
les géants. Je vous
aiderai de ma force.
```

Largeurs mesurées : `[131, 127, 132] px` (marge nette avant le portrait).

Pour ne pas affaiblir le contrôle global des codes de contrôle, [build_localization.py](../tools/build_localization.py) n’accepte la suppression de `<FF20>` que lorsque le manifeste porte explicitement `"autoriser_suppression_ff20": true` sur l’entrée concernée. Les `86` autres occurrences de `<FF20>` du jeu restent strictement inchangées.

## Empreintes

- ROM Alpha 134 : CRC32 `C78B3BF0`, SHA-256 `00661d205a93a49bad2dbca3c04fc54ec18ba0e8243d2b15dfaecba8520604c8`.
- Patch `patches/bahamut-fr-alpha-134.xdelta` : `203 092` octets, SHA-256 `394bc85268a0680eccfaaaf46c91c79423f94295099325dce3c272003de235be`.
- Réapplication `xdelta3 -d` sur `jp.nds` : identique octet pour octet.
