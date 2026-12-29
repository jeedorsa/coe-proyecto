# Proyecto final · 4 horas en pareja

Una institución educativa vive de que sus estudiantes **se queden** y **paguen**. Cada pareja elige **uno** de estos cuatro problemas y lo resuelve con datos públicos reales, con lo que vimos en el curso: cargar, limpiar, agrupar, graficar, Power BI e IA que se verifica.

| Proyecto | Pregunta de negocio | Datos |
|---|---|---|
| **A · Deserción** | ¿Quiénes abandonan la carrera y qué señal aparece antes? | 4.424 estudiantes universitarios |
| **B · Morosidad estudiantil** | ¿Quiénes se atrasan en la matrícula y el atraso anticipa la deserción? | Los mismos 4.424 estudiantes |
| **C · Churn en cursos en línea** | ¿Quiénes se dan de baja de un curso y en qué semana? | Unas 32.000 matrículas en cursos en línea de una universidad |
| **D · Alerta temprana** | Con la primera evaluación, ¿podemos saber quién va a abandonar o reprobar? | Los mismos cursos en línea, con las notas de cada evaluación |

---

## Las 4 horas

| Bloque | Tiempo | Qué haces | Lo vimos en |
|---|---|---|---|
| 1 · Cargar y conocer | 30 min | `read_csv` o `read_excel`, `shape`, `info()`, `head()` y `value_counts()` de la columna objetivo | Clase 2 |
| 2 · Limpiar | 45 min | Tipos de dato, nulos con su porcentaje y las 4 balas, duplicados, códigos raros. Guardas la tabla limpia en `datos/procesados/` | Clase 3 |
| 3 · Responder | 75 min | `groupby` con tasas (%), tramos de edad o de monto, la tabla que responde la pregunta | Clase 4 |
| 4 · Gráficos y tablero | 60 min | 2 o 3 gráficos con título que dice la conclusión. Tablero en Power BI web con la tabla resumen | Clases 5 y 6 |
| 5 · IA que se verifica | 15 min | Le pides a la IA una lectura de tu tabla y compruebas cada número con pandas | Clase 7 |
| 6 · Preparar la demo | 15 min | Guion de 10 minutos: pregunta, hallazgo, gráfico, acción propuesta | Clase 8 |

**La regla del proyecto:** cada conclusión lleva un número calculado por ti («el 32 % de los becados…»), no una impresión.

**Entregable:** el cuaderno corre de principio a fin, la tabla limpia en `datos/procesados/`, el tablero, el registro de prompts y el guion. La revisión y la demo usan la lista de `S8_Demo_final.md` (el punto 7, cruces con `merge`, aplica solo si unen tablas).

---

## A · Deserción estudiantil (retención)

**Datos:** *Predict Students' Dropout and Academic Success*, UCI Machine Learning Repository. 4.424 estudiantes, 37 columnas, sin nulos. Licencia CC BY 4.0.
Descarga sin cuenta: https://archive.ics.uci.edu/dataset/697/predict+students+dropout+and+academic+success → botón **Download** → `data.csv` (520 KB).

```python
df = pd.read_csv("datos/crudos/data.csv", sep=";")   # el archivo usa punto y coma
```

**Columnas clave:** `Target` (Dropout = abandonó, Enrolled = sigue, Graduate = se tituló), `Course`, `Scholarship holder`, `Debtor`, `Tuition fees up to date`, `Age at enrollment`, `Daytime/evening attendance`, `Curricular units 1st sem (approved)`, `Curricular units 1st sem (grade)`.

**Preguntas guía:**
1. ¿Qué porcentaje abandona?
2. ¿En qué carreras (`Course`) es más alta la deserción? Las carreras vienen como códigos: tradúcelas a nombre con la tabla de la página de UCI.
3. ¿Cambia la deserción con la beca? ¿Y con la edad al matricularse (arma tramos: hasta 20, 21-25, 26-35, más de 35)?
4. **La señal temprana:** compara las unidades aprobadas en el primer semestre entre los que abandonan y los que se titulan.
5. ¿Qué perfil tiene el mayor riesgo y cuántos estudiantes son?

**Ojo:** las columnas son números, pero muchas son códigos (1 = sí, 0 = no). Tradúcelas antes de graficar.

**Cierre:** un semáforo de deserción con 2 o 3 reglas simples (por ejemplo, «rojo: aprobó 0 unidades en el primer semestre») y cuántos estudiantes caen en cada color.

---

## B · Morosidad en pagos estudiantiles

**Datos:** los mismos del proyecto A (descarga e instrucción de lectura iguales).

**Columnas clave:** `Tuition fees up to date` (1 = matrícula al día, 0 = atrasada), `Debtor` (1 = tiene deuda), `Scholarship holder`, `Daytime/evening attendance`, `Age at enrollment`, `Displaced`, `Course`, `Target`.

**Preguntas guía:**
1. ¿Qué porcentaje tiene la matrícula atrasada? ¿Y qué porcentaje tiene deuda?
2. ¿Quiénes se atrasan más: becados o no becados, turno día o noche, por tramo de edad, por carrera?
3. **La pregunta de plata:** entre los que tienen la matrícula atrasada, ¿qué porcentaje termina abandonando? Compáralo con los que están al día.
4. ¿Cuántos estudiantes hay en el segmento con más atraso? (Una tasa alta en un grupo de 10 personas no mueve la caja.)

**Ojo:** el porcentaje de un segmento se lee junto con su tamaño. Muestra siempre las dos cosas.

**Cierre:** la lista de prioridades para cobranza: los 3 segmentos a llamar primero, con su tasa de atraso y cuántos estudiantes son.

---

## C · Churn en cursos en línea

**Datos:** *Open University Learning Analytics Dataset (OULAD)*, UCI Machine Learning Repository. Cursos en línea de la Open University (Reino Unido): 7 cursos, más de 30.000 estudiantes. Licencia CC BY 4.0.
Descarga sin cuenta: https://archive.ics.uci.edu/dataset/349/open+university+learning+analytics+dataset → **Download** (zip de 44,6 MB). Usa solo `studentInfo.csv` y `studentRegistration.csv`. **No abras `studentVle.csv`**: pesa 433 MB y no lo necesitas.

```python
info = pd.read_csv("datos/crudos/studentInfo.csv")
registro = pd.read_csv("datos/crudos/studentRegistration.csv")
llave = ["code_module", "code_presentation", "id_student"]   # una fila = un estudiante en un curso
matriculas = info.merge(registro, on=llave, how="left")
```

**Columnas clave:** `final_result` (Distinction, Pass, Fail o Withdrawn = se retiró), `date_unregistration` (el día de la baja, contado desde el inicio del curso; vacío si no se dio de baja), `code_module` (el curso), `num_of_prev_attempts` (veces que ya lo intentó), `studied_credits` (créditos que lleva a la vez), `age_band`, `highest_education`, `imd_band` (nivel de pobreza de la zona donde vive).

**Preguntas guía:**
1. ¿Qué porcentaje se retira? ¿En qué curso es más alto?
2. **¿Cuándo se van?** Pasa `date_unregistration` a semanas (`// 7`) y cuenta las bajas por semana. ¿Cuántas ocurren antes de empezar el curso y cuántas en el primer mes?
3. ¿Se retiran más los que repiten el curso o los que llevan muchos créditos a la vez?
4. ¿Cambia el retiro con el nivel de pobreza de la zona (`imd_band`) o con la educación previa?

**Ojo:** `date_unregistration` tiene muchos vacíos, y ahí el vacío **significa algo** (no se dio de baja). Antes de aplicar las 4 balas, cuenta los vacíos y decide. Revisa también que el `merge` no cambie la cantidad de filas.

**Cierre:** la semana crítica (cuándo se va la mayoría) y el perfil a contactar antes de esa semana, con cuántos estudiantes son.

---

## D · Alerta temprana: la primera evaluación

**Datos:** los mismos del proyecto C (OULAD). Usa `studentInfo.csv`, `assessments.csv` y `studentAssessment.csv`.

```python
info = pd.read_csv("datos/crudos/studentInfo.csv")
evaluaciones = pd.read_csv("datos/crudos/assessments.csv")
notas = pd.read_csv("datos/crudos/studentAssessment.csv")
```

**Columnas clave:** en `evaluaciones`, `assessment_type` (TMA = tarea corregida por un tutor, CMA = corregida por computadora, Exam = examen final) y `date` (el día límite); en `notas`, `score` (de 0 a 100) y `date_submitted`; en `info`, `final_result`.

**Preguntas guía:**
1. Para cada curso, ¿cuál es la primera TMA (la de `date` más chica)?
2. Une la nota de esa primera TMA a cada estudiante. Los que no aparecen **no la entregaron**: usa `how="left"` y no los borres, son el grupo más importante.
3. Arma tramos: no entregó, menos de 40 (desaprobado), 40 a 69, 70 o más. ¿Qué porcentaje de cada tramo termina en Withdrawn o en Fail?
4. ¿Cuántas semanas después de esa primera tarea se van, en promedio, los que se retiran? Es el tiempo que hay para actuar.

**Ojo:** un estudiante puede estar en más de un curso. La llave es `code_module` + `code_presentation` + `id_student`, no solo `id_student`. Muestra las filas antes y después de cada `merge`.

**Cierre:** una regla de alerta («si no entrega la primera tarea, llamarlo esa semana») con cuántos estudiantes activaría y qué porcentaje de ellos termina abandonando.

---

## Para la IA (bloque 5)

Pega en el chat tu **tabla resumen** (no los datos de cada persona) y pide:

> Esta tabla muestra la tasa de [deserción / atraso / retiro] por segmento. Dime los 3 segmentos de mayor riesgo y cuántas personas tiene cada uno. Usa solo los números de la tabla.

Después comprueba cada número con pandas y anota en `docs/registro_de_prompts.md` qué acertó y qué no.
