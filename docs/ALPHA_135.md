# Alpha 135 — Reflow ciblé des narrations flottantes (type `5`)

## Contexte

Sur la capture MelonDS de `data/event/event_txt.dpk/11f0e92a/47/1` (`Kamo-Ouga... En portant l’org / ueil`), le moteur a coupé un mot en deux à cause d’une ligne trop longue après expansion de la balise de nom `<FF56><FF30>x6`.

Grâce à `tools/event_script.py`, ce type de texte est identifiable exactement dans `data/event/event.dpk` : **`opcode 0x10` avec `args[0] == 5`** (`98` entrées de narration flottante sur `1 245` messages événementiels).

## Correctif appliqué

- **69 entrées de type `5`** redécoupées proprement aux limites de mots ≤ **`175 px`** (balises de nom estimées prudemment à `64 px`, équivalent `Kamo-Ouga`) — voir [corrections-alpha-135.json](../reports/corrections-alpha-135.json).
- **0** dialogue normal (`args[0] != 5`) modifié.
- **0** code de contrôle modifié ou perdu (`<FF11>`, `<FF16>`, `<FF1F>`, `<FF20>`, `<FF5X><FF30>x6` strictement préservés).
- **4 coquilles** corrigées au passage dans ces mêmes entrées (`=Ouga` → `-Ouga`, `L’héros` → `Le héros`, `brandillé` → `brandi`, `seul j ai` → `seul j’ai`).

Exemple vérifié (`11f0e92a/47/1`) :
```text
<FF16><FF56><FF30>...-Ouga<FF1F><FF11>... En    (148 px)
portant l’orgueil de sa                         (145 px)
lignée comme une colère                         (152 px)
envers lui-même.<FF1F>                          (107 px)
```

## Empreintes

- ROM Alpha 135 : CRC32 `364E7319`, SHA-256 `cdd06e65841d7d0fb8874f7c00fa5736eaef8e63f396511cf283072638e8a40e`.
- Patch `patches/bahamut-fr-alpha-135.xdelta` : `203 149` octets, SHA-256 `8751a57403265b32b976501e2b3197a80b43ca22161ce9b3968fd816d93a8c75`.
- Réapplication `xdelta3 -d` sur `jp.nds` : identique octet pour octet.
