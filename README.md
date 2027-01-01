# ThePower_5_Proyecto_Final

# 📖 Proyecto Final: Análisis exploratorio de ventas de Olist
Brazilian E-Commerce Public Dataset by Olist

### 📌 Descripción
Este proyecto realiza un análisis exploratorio de datos (EDA) de las ventas de Olist, una plataforma de comercio electrónico de Brasil, entre enero de 2017 y agosto de 2018.

Datos procedentes de: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

Se trabaja con cinco tablas sobre pedidos, artículos, productos, clientes y pagos, que se unen para obtener un único conjunto de datos con el que analizar la actividad comercial.

Además, se incorpora una fuente externa con el calendario de festivos y rebajas de Brasil (2017-2018) para estudiar su posible relación con las ventas. Es un fichero Excel generado con IA a partir de fechas recopiladas en internet.

Antes de integrar los datos, cada tabla se revisa y se limpia por separado, lo que facilita entender su contenido y detectar incidencias. Tras la unión se realiza el análisis exploratorio y estadístico, y los resultados se visualizan en un dashboard.


### 📋 Diccionario de datos
Columnas del conjunto de datos final, tras la limpieza y la unión. Nuestro conjunto de datos presenta un total de 108269 filas y 29 columnas.
La descripción de las columnas originales está disponible en el enlace de Kaggle.

| Columna | Descripción |
|---|---|
| `order_id` | Identificador del pedido |
| `customer_id` | Identificador del cliente en cada pedido |
| `order_purchase_timestamp` | Fecha y hora de compra |
| `order_approved_at` | Fecha y hora de aprobación del pago |
| `order_delivered_carrier_date` | Fecha y hora de entrega al transportista |
| `order_delivered_customer_date` | Fecha y hora de entrega al cliente |
| `order_estimated_delivery_date` | Fecha de entrega estimada |
| `order_item_id` | Número del artículo dentro del pedido |
| `product_id` | Identificador del producto |
| `shipping_limit_date` | Fecha límite para entregar al transportista |
| `price` | Precio del artículo |
| `freight_value` | Coste de envío del artículo |
| `customer_unique_id` | Identificador único de la persona |
| `customer_zip_code_prefix` | Primeros 5 dígitos del código postal |
| `customer_city` | Ciudad del cliente |
| `customer_state` | Estado del cliente |
| `product_category_name` | Categoría del producto |
| `product_weight_g` | Peso del producto en gramos |
| `boleto` | Importe del pedido pagado con boleto |
| `credit_card` | Importe pagado con tarjeta de crédito |
| `debit_card` | Importe pagado con tarjeta de débito |
| `voucher` | Importe pagado con vale |
| `total_pagado` | Importe total pagado por el pedido |
| `num_pagos` | Número de pagos del pedido |
| `max_cuotas` | Máximo de cuotas del pedido |
| `fecha` | Fecha de compra sin hora |
| `nombre_evento` | Nombre del festivo, rebaja o fecha conmemorativa |
| `tipo_evento` | Tipo de día |


### 🎯 Objetivos

#### Objetivo general
Analizar el comportamiento de las ventas de Olist, identificando patrones de compra, tendencias comerciales y posibles relaciones entre los días festivos y la actividad de los clientes.

El proyecto cubre: 
- Transformación y limpieza profunda de los datos. 
- Análisis descriptivo de los datos. 
- Análisis estadístico de los datos. 
- Visualización de los datos. 
- Dashboard operativo. 
- Informe explicativo del análisis.  

#### Objetivos específicos
1. Integrar los diferentes conjuntos de datos mediante sus identificadores comunes.
2. Realizar la limpieza de los datos, identificando valores nulos, duplicados e inconsistencias.
3. Transformar y preparar las variables necesarias para el análisis.
4. Analizar la evolución de las ventas, las categorías, las regiones, las formas de pago, el gasto por pedido, las entregas, la recurrencia de los clientes y las posibles diferencias en las ventas según el tipo de día (festivos, rebajas, fechas conmemorativas y días normales).
5. Realizar un análisis estadístico para comprobar la relevancia de las diferencias y relaciones observadas.
6. Desarrollar un dashboard interactivo que permita visualizar los principales resultados.


### 📂 Estructura del proyecto
```text
ThePower_5_Proyecto_Final
├── data/
│   ├── processed (generados)
│   │   ├── olist_calendar_fi.csv
│   │   └── olist_merged.csv
│   └── raw (datos originales)
│   │   ├── calendario_festivos_rebajas_brasil_2017_2018.xlsx
│   │   ├── olist_customers_dataset.csv
│   │   ├── olist_order_items_dataset.csv
│   │   ├── olist_order_payments_dataset.csv
│   │   ├── olist_orders_dataset.csv
│   │   └── olist_products_dataset.csv
│
├── notebooks/ : hojas de trabajo
│   ├──1_preliminar.ipynb
│   ├── 2_limpieza_union.ipynb
│   ├── 3_festivos_union.ipynb
│   └── 4_eda.ipynb
│
├── src
│   ├── se_eda.py
│   ├── sl_limpieza.py
│   └── sp_preliminar.py
│
├── .gitignore : ficheros que no se deben transferir al GitHub
├── Olist_PowerBI.pbix
├── README.md
└── requirements.txt
```

### 🛠️ Instalación y requisitos
**EDA y análisis de los datos:**<br>
- Python 3.14.7
- VS Code con las extensiones de Python y Jupyter
- pandas, NumPy, Matplotlib, Seaborn, SciPy y openpyxl

Para instalar las librerías, desde la carpeta principal del proyecto: `pip install -r requirements.txt`

**Dashboard y visualización de los datos:**<br>
- Power BI Desktop


### 📊 Resultados y conclusiones
#### 1. EDA preliminar (1_preliminar.ipynb)
Para realizar el análisis se han seleccionado cinco conjuntos de datos
del dataset Brazilian E-Commerce Public Dataset by Olist, disponibles
en Kaggle y un calendario con los dias festivos y comerciales.

Revisión de cada tabla: unas filas de ejemplo, dimensiones, tipos de datos, nulos, duplicados y estadísticos numéricos .
En general no se han añadido las frecuencias categóricas poque hay muchas columns de ID que son de un oslo valor y no son necesarias.
No hay filas duplicadas en los datasets.

Los dataset utilizados son los siguientes:

**Orders (`olist_orders_dataset.csv`)** 99441 filas
Contiene información general de cada pedido.
Contiene nulos en las fechas de aprobación (160), envío (1.783) y entrega (2.965).

**Order Items Dataset (`olist_order_items_dataset.csv`)** 112.650 filas
Artículos de cada pedido. Un pedido con varios artículos ocupa varias filas.
El total de un pedido es la suma de price y freight_value de todos sus artículos.

**Products Dataset (`olist_products_dataset.csv`)** 32.951 filas
Products tiene 610 productos sin categoría y valores nulso en las mismas filas a revisar.

**Customers Dataset (`olist_customers_dataset.csv`)** 99.441 filas
Hay que revisaer las ciudade y estaods por si se puedn homogenizar
codigo posta solo cotnine lios 5 preimers digitis, se deba pasar a texto para no perder los 0 inicales.

**Payments Dataset (`olist_order_payments_dataset.csv`)** 103.886 filas
Pagos de cada pedido. Un pedido puede pagarse con varios métodos.

**Calendar (`calendario_festivos_rebajas_brasil_2017_2018.xlsx`)** 50 eventos
Contiene las hojas resumen, calendario 2017, calendario 2018 y 2017_2018 (listado unificado).


#### 2. Limpieza y unión de datos (`2_limpieza_union.ipynb`)
Se eliminan los pedidos de 2016 y los realizados desde el 1 de septiembre de 2018 (periodos con muy pocos registros).
Se eliminan los valorse nulos y las fechas incoherentes  que aparecen en orders, nos quedaremso solo con ventas completas.  Tambien se elimina la columna `order_status` al quedarnos unicamente con status delivered.

 Mantenemos una fila por aritculo, sin agurpar por pedido.
 Se elimina la columna `seller_id`, ya que no se analizarán los vendedores en este estudio.

Las caterogias con nulos se marcan con 'sin_categoria'.
se eliminan las columnas: `product_name_lenght`, `product_description_lenght`, `product_photos_qty`, `product_length_cm`, `product_height_cm` y `product_width_cm` que contienen valores nulos y no se usaran.
En `product_weight_g` tenemos valores nulos y con valor 0, estos se imputaran con la mediana de su categoria, exceptlo los 'sin_categoria' que seran con la mediana global.
Se unifican las categorías casa_conforto_2 con casa_conforto y eletrodomesticos_2 con eletrodomesticos pra minimizar las categorias.

`customer_zip_code_prefix` se conveirte a texto para conservar el 0, 5 digitos.
Se homogenizan ciudades mal nombradas y con estados comunes.

Se corrigen las indcidencias con los pagos y se genera un nuevo df conviertiendo los `payment_type` en columnas (`boleto`, `credit_card`, `debit_card` y `voucher`). De esto modo, dentro de la linea de pedido vemos si se ha pagado por partes que cantidad, que tipo de pago se ha usado y el total, evitando multiplicar filas.

**Union entre olist**
Las tablas se unen mediante order_id, customer_id y product_id.
Pedidos y articulos se unen con inner join, el reto de tablas con left join.

Al unir artículos y pagos, un mismo pedido puede repetirse en varias filas. Para contar pedidos se usan valores únicos de order_id, y los importes se agregan por pedido antes de unir.
Se genera el fichero CSV: `olist_merged.csv`

#### 3. Festivos y union final (`3_festivos_union.ipynb`)
En el excel del calendario le eliminamos las columnas que no se van a usar, nos quedamos con `fecha`, `nombre_evento` y `tipo_evento`.
Al dataset final de Olist se le crea la columna `fecha` que corresponde a  la fecha de `order_purchase_timestamp`, sin la hora.
Se unen las ventas con el calendario por la columna `fecha` con una unión 'left', para conservar todas las ventas. Los días sin evento quedan con valores nulos.

Resume final del df:
- **Cada fila** es un artículo vendido (108269 filas).
- **Pedidos:** 94819 distintos. Un pedido ocupa varias filas si tiene varios artículos.
- **Pagos:** 99026, resumidos por pedido y repetidos en cada uno de sus artículos.

Se genera el fichero CSV: `olist_calendar_fi.csv`

#### 4. EDA (`4_eda.ipynb`)
Análisis de la evolución temporal de las ventas, categorías qué más venden, regiones dónde se compra más, métodos de pago más usado, efecto de los festivos, el tiempo que tardan las entregas, cuanto gastan por pedido y recurrencia en enla comprar.

**Principales conclusiones**
Periodo analizado: enero de 2017 a agosto de 2018.
- Las ventas crecen en 2017 y se estabilizan en 2018, con el pico en el Black Friday.
- SP, RJ y MG concentran el 67 % de los pedidos y el 63 % del importe (productos más envío). SP tiene el importe medio por pedido más bajo de los tres (143 BRL, frente a 167 en RJ y 161 en MG).
- La tarjeta de crédito supone el 78 % del importe pagado.
- Solo un 3 % de los clientes repite compra.
- La categoría con más artículos vendidos es cama_mesa_banho; la de mayor facturación (sin envío), beleza_saude.
- La entrega tarda de media 12,5 días (mediana 10) y cerca del 7 % de los pedidos entregados llega después de la fecha estimada.
- El gasto mediano por pedido (productos más envío) es de 105 BRL y la media de 161 BRL: unos pocos pedidos muy caros suben la media.

En los festivos nacionales se compra menos que en un día sin evento. La media más alta de las fechas de rebajas se debe en gran parte al Black Friday. Es una comparación descriptiva, con pocos días por grupo y sin ajustar por tendencia ni día de la semana. esto ya no es certo al rrealizr la estadistica, qeu da minima la diferencia entre periodos. como lo redacto mejor?

Tambien se han realizado verificaciones estadisticas para ver la tendencia de los datos:
- **Distribución del importe por pedido (`analisis_importe`):** Deduplicación por `order_id` sobre `total_pagado` para calcular estadísticos descriptivos, detección de valores atípicos mediante regla IQR (`Q3 + 1,5 × IQR`) y visualización con *boxplot* en escala logarítmica.
- **Impacto de eventos en pedidos diarios (`test_eventos`):** Agregación diaria de `order_id` únicos sobre el rango `2017-01-01`–`2018-08-31` (días sin pedidos rellenados a `0`, cruce con `tipo_evento`). Comparación global no paramétrica mediante **Kruskal-Wallis** y contrastes bilaterales frente a `dia normal` con **Mann-Whitney U**.
- **Relación del flete con peso y precio (`correlacion_flete`):** Análisis de correlación por rangos de **Spearman** ($\rho$ y valor *p*, reportando el tamaño muestral válido tras convertir pesos `0` a nulo) entre `freight_value`, `product_weight_g` y `price`.
- **Asociación pago–región (`asociacion_pago_estado`):** Asignación del método de pago principal por pedido (`idxmax` entre `boleto`, `credit_card`, `debit_card` y `voucher`), contraste de independencia **chi-cuadrado** ($\chi^2$) frente a `customer_state` y medición de intensidad con **V de Cramér**.

### 🤝 Contribuciones

Cualquier sugerencia o propuesta de mejora será bienvenida. 

### ✒️ Autor

Marta Botey <br>
 Base de dato de kaagle de Olist: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
 Base de datos festivos: Generada con IA.