# Proyecto final · 4 horas en pareja

Una institución educativa vive de que sus estudiantes **se queden** y **paguen**. Cada pareja elige **uno** de estos cuatro problemas y lo resuelve con datos públicos reales, con lo que vimos en el curso: cargar, limpiar, agrupar, graficar, Power BI e IA que se verifica.

| Proyecto | Pregunta de negocio | Datos |
|---|---|---|
| **A · Deserción** | ¿Quiénes abandonan la carrera y qué señal aparece antes? | 4.424 estudiantes universitarios |
| **B · Morosidad estudiantil** | ¿Quiénes se atrasan en la matrícula y el atraso anticipa la deserción? | Los mismos 4.424 estudiantes |
| **C · Riesgo de no pago** | ¿Quién no va a pagar el próximo mes? | 30.000 clientes de crédito |
| **D · Churn (retención de clientes)** | ¿Quiénes se van y cuánto ingreso se pierde? | 7.043 clientes de una empresa de servicios |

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

## C · Riesgo de no pago

**Datos:** *Default of Credit Card Clients*, UCI Machine Learning Repository. 30.000 clientes de tarjetas de crédito de Taiwán, de abril a septiembre de 2005. Licencia CC BY 4.0.
Descarga sin cuenta: https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients → **Download** → `default of credit card clients.xls` (5,3 MB).

```python
# Es Excel antiguo (.xls). Si pandas pide xlrd, instálalo una vez: pip install xlrd
df = pd.read_excel("datos/crudos/default of credit card clients.xls", header=1)   # los nombres están en la fila 2
```

**Columnas clave:** `default payment next month` (1 = no pagó), `PAY_0` (estado de pago en septiembre: -1 = pagó a tiempo, 1 = un mes de atraso, 2 = dos meses…), `LIMIT_BAL` (límite de crédito), `AGE`, `EDUCATION`, `BILL_AMT1` (lo facturado en septiembre), `PAY_AMT1` (lo pagado).

**Preguntas guía:**
1. ¿Qué porcentaje no paga?
2. ¿Cómo cambia el impago según los meses de atraso en septiembre (`PAY_0`)?
3. ¿Y según el límite de crédito (en tramos) y la edad?
4. ¿Los que pagan menos de lo facturado (`PAY_AMT1` menor que `BILL_AMT1`) dejan de pagar más?

**Ojo:** revisa `value_counts()` de `PAY_0`, `EDUCATION` y `MARRIAGE`: aparecen códigos que la documentación no explica. Decide qué hacer con ellos y escríbelo.

**Cierre:** un semáforo de riesgo (verde, amarillo, rojo) con reglas simples, la tasa de impago real de cada color y cuántos clientes hay en cada uno.

---

## D · Churn: clientes que se van

**Datos:** *Telco Customer Churn* (datos de muestra de IBM), en Kaggle: https://www.kaggle.com/datasets/blastchar/telco-customer-churn. 7.043 clientes, 21 columnas. Para descargar necesitas una cuenta gratuita de Kaggle. Archivo: `WA_Fn-UseC_-Telco-Customer-Churn.csv`.

**Columnas clave:** `Churn` (Yes = se fue), `Contract`, `tenure` (meses como cliente), `PaymentMethod`, `MonthlyCharges`, `TotalCharges`, `InternetService`, `TechSupport`.

**Preguntas guía:**
1. ¿Qué porcentaje se fue?
2. ¿Cómo cambia el churn por tipo de contrato y por antigüedad (`tenure` en tramos)?
3. ¿Y por medio de pago?
4. ¿Cuánto ingreso mensual (`MonthlyCharges`) se perdió con los que se fueron?

**Ojo:** `TotalCharges` llega como texto y tiene celdas en blanco. Conviértelo con `pd.to_numeric()` como en la clase 3 y decide qué hacer con los vacíos (4 balas).

**Cierre:** 3 acciones de retención, cada una con su segmento, cuántos clientes son y el ingreso mensual en juego.

---

## Para la IA (bloque 5)

Pega en el chat tu **tabla resumen** (no los datos de cada persona) y pide:

> Esta tabla muestra la tasa de [deserción / atraso / impago / churn] por segmento. Dime los 3 segmentos de mayor riesgo y cuántas personas tiene cada uno. Usa solo los números de la tabla.

Después comprueba cada número con pandas y anota en `docs/registro_de_prompts.md` qué acertó y qué no.
