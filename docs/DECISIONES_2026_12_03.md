# Corrección del 03/12/2026: la fricción de Martin mezclaba Fanning y Darcy

## Qué estaba mal

`correlations/singlephase.py::martin_friction` dividía entre 4 los términos ζ₀ y ζ₁,₀ de Martin
(1996) / VDI (16/Re, 149/Re + 0.9625 y 9.75/Re^0.289), pero conservaba los coeficientes 3.8, 0.18
y 0.36 de la fórmula, que están escritos para el factor de tipo Darcy ζ. El resultado no era ni ζ
ni ζ/4. Además, `martin_vdi` metía ese factor en el Nusselt, donde Martin usa ζ. Lo detectó
F. J. González Gallero (Universidad de Cádiz).

## Corrección

- `martin_zeta(Re, β)` devuelve el ζ de Martin tal como está publicado.
- `martin_friction` devuelve el factor de Fanning, ζ/4, que es lo que espera la pérdida de carga
  (`dp = 4 f (L/D_h) G²/2ρ`).
- `martin_vdi` (agua) y, por tanto, la ebullición y la condensación en placas que lo llaman usan ζ.

## Reanclaje de las placas (`data/placas_alfanova.yaml`)

El ángulo y la corrección de Nusselt se identifican sobre el punto de selección del AlfaNova
27-30H (§9.6.4). Con la fórmula corregida:

| | Antes | Ahora |
|---|---|---|
| β (las dos unidades) | 71.6° (banda 67–74°) | **80.05°** (banda 78.3–80.7°) |
| φc·φv | 1.537 (banda 1.12–2.06; proyectada 2.37) | **1.140** (banda 0.90–1.26; proyectada 1.50) |
| Reparto agua / pared / refrigerante | 0.586 / 0.096 / 0.317 | 0.431 / 0.096 / 0.473 |

80° queda en el extremo alto de las placas H y del rango de ángulos de la base de Martin. Hay que
declararlo.

## Hallazgo: el desrecalentador llega a saturación

Con el Nusselt bien escrito, el desrecalentador 16-10H transfiere más calor, y el margen del
criterio de no condensación del §9.6.7 se agota:

| Caso (sistema resuelto) | Antes | Ahora |
|---|---|---|
| M-1, retorno 35 °C (diseño) | 5.65 K, 1837 W | 0.50 K, 2005 W |
| M-1, retorno 25 °C (verificación RS-17) | 1.31 K, 1955 W | **condensa**, título 0.968, 2326 W |
| M-3, retorno 35 °C | 1.06 K, 2148 W | **condensa**, título 0.967, 2440 W |
| M-3, retorno 30 °C | título 0.992 | título 0.943 |
| Selección en el punto de diseño, 16-10H | 5.7 K | 0.11 K |
| Selección en el punto de diseño, 27-30H | condensa el 4 % | condensa el 6 % |

La selección del 16-10H se mantiene, porque sigue siendo la unidad que menos condensa. Pero el
criterio del §9.6.7 ya no se cumple en el extremo frío de M-1, y el suelo de retorno de RS-17 deja
de protegerlo. **Pendiente de decisión del autor**: aceptar la condensación parcial también en
verano, como ya se aceptó en invierno (decisión del 25/09/2026), o revisar el criterio.

## Discrepancias con la tesis depositada

- La ec. (9-14) no es la de Martin: escribe la forma genérica C·Re^m·Pr^1/3·(μ/μw)^0.14.
- Las cifras de los capítulos 9 a 13 en depósito se calcularon con la fricción mezclada. Las hojas
  `docs/cifras_*.md` se regeneran con la corrección; la diferencia entre las dos es la fe de
  erratas.

Las pruebas que fijaban las cifras anteriores conservan el valor antiguo en un comentario con
fecha y motivo.

## Decisión del autor del 04/12/2026: condensación parcial en el desrecalentador

Se acepta la condensación parcial en el desrecalentador también en verano, como ya se aceptó en
invierno el 25/09/2026. En `envelope.evaluate`, el margen de no condensación (RS-17, §9.6.7) se
sigue calculando y publicando, pero su estado pasa a ser `informativo`: no hace inadmisible el
punto. El campo `cumpliria` dice si se respetaría. Prueba:
`test_el_margen_de_no_condensacion_es_informativo`.

Consecuencias:
- Algunos puntos de M-1 y M-3 que antes eran no admisibles solo por este criterio pasan a ser
  admisibles. Las hojas de los capítulos 11 y 12 deben regenerarse (`notebooks/06`, `07`).
- La métrica de H3 sobre RS-17 pasa a ser descriptiva; hay que decirlo en la tesis.

## Discrepancia: los 9.28 kW del catálogo

CLAUDE.md compara los 9.49 kW del equilibrio de M-2 con los «9.28 kW del catálogo». Esos 9.28 kW
se interpolaron a 46.8 °C de condensación (revisión antigua). El equilibrio actual condensa a
44.88 °C, y el catálogo a 2/45 °C da 9.46 kW, unos 9.47 kW interpolados: la diferencia es del
0.2 %, no del 3 %.
