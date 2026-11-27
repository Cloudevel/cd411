# Fuentes de las figuras de cd411

Las figuras de `img/02`, `img/03` e `img/10` se generan con el script
`generar_figuras.py`. No contienen texto: las leyendas y los pies de figura
están en el *markdown* de los *notebooks*, junto a cada imagen.

El logotipo de portada `img/cloudevel.png` no se genera aquí y no debe
modificarse.

## Regenerar las figuras

Desde la raíz del repositorio, con Python 3 (solo la biblioteca estándar):

```bash
python3 img/_fuentes/generar_figuras.py
```

El script sobrescribe los SVG. No modifica los *notebooks* ni el logotipo.
