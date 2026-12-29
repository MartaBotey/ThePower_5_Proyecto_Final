# ThePower_5_Proyecto_Final

# 📖 Proyecto Final: Análisis exploratorio de ventas de Olist
Brazilian E-Commerce Public Dataset by Olist

### 📌 Descripción
Este proyecto realiza un análisis exploratorio de datos (EDA) de las ventas de Olist, una plataforma de comercio electrónico de Brasil.

Datos procedentes de: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

Se trabaja con cinco tablas sobre pedidos, artículos, productos, clientes y pagos, que se unen para obtener un único conjunto de datos con el que analizar la actividad comercial.

Además, se incorpora una fuente externa con el calendario de festivos y rebajas de Brasil (2017–2018) para estudiar su posible relación con las ventas. Es un Excel generado con IA a partir de fechas recopiladas en internet.

Ante de integrar los datos se realiza la limpieza y transformación, hay muchs tables y es lo amanera mas facil que he visto para entender cada una de elles. Tras las uniones se realiza el EDA y un dashboard para visualizar los resultados.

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
4. Analizar la evolución de las ventas a lo largo del tiempo.
5. Identificar los productos y las categorías con mayores ventas.
6. Comparar las ventas entre diferentes regiones de Brasil.
7. Estudiar las posibles diferencias en las ventas entre días festivos y no festivos.
8. Realizar un análisis estadístico para identificar tendencias y patrones.
9. Desarrollar un dashboard interactivo que permita visualizar los principales resultados.

### 📂 Estructura del proyecto
```text
ThePower_5_Proyecto_Final
├── data/
│   ├── processed (generados)
│   │   ├── olist_calendar.csv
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
│   ├── sf_festivos.py
│   ├── sl_limpieza.py
│   └── sp_preliminar.py
│
├── .gitignore : ficheros que no se deben transferir al GitHub
├── README.md
└── requirements.txt
```

### 🛠️ Instalación y requisitos
EDA y análisis de los datos: 
    - Python 3.14.7
    - VS Code
    - Pandas

 Dashboard y visualización de los datos.
    - PowerBi


### 📊 Resultados y conclusiones
#### 1. EDA preliminar (1_preliminar.ipynb)
Para realizar el análisis se han seleccionado cinco conjuntos de datos
del dataset Brazilian E-Commerce Public Dataset by Olist, disponibles
en Kaggle y un calendario con los dias festivos y comerciales.

Revisión de cada tabla: dimensiones, tipos de datos, nulos, duplicados, estadísticos numéricos y frecuencias categóricas.

No hay filas duplicadas en los cinco CSV.
Orders tiene nulos en las fechas de aprobación (160), envío (1.783) y entrega (2.965).
Products tiene 610 productos sin categoría.

Las columnas de cada uno de ellos són las siguietnes:

**1.1. Orders (`olist_orders_dataset.csv`)** 99441 filas
Contiene información general de cada pedido, sus columnas són:
- `order_id`: Identificador del pedido
- `customer_id`: Identificador del cliente en ese pedido
- `order_status`: Estado del pedido
- `order_purchase_timestamp`: Fecha y hora de compra
- `order_approved_at`: Fecha de aprobación del pago
- `order_delivered_carrier_date`: Fecha de entrega al transportista
- `order_delivered_customer_date`: Fecha de entrega al cliente
- `order_estimated_delivery_date`: Fecha estimada de entrega

**1.2. Order Items Dataset (`olist_order_items_dataset.csv`)** 112.650 filas
Artículos de cada pedido. Un pedido con varios artículos ocupa varias filas:
- `order_id`: Identificador del pedido
- `order_item_id`: Número de artículo dentro del pedido
- `product_id`: Identificador del producto
- `seller_id`: Identificador del vendedor
- `shipping_limit_date`: Fecha límite para que el vendedor entregue al transportista
- `price`: Precio del artículo (BRL)
- `freight_value`: Coste de envío del artículo (BRL)
El total de un pedido es la suma de price y freight_value de todos sus artículos.

**1.3. Customers Dataset (`olist_customers_dataset.csv`)** 99.441 filas
- `customer_id`: Clave para unir con orders; es distinta en cada pedido
- `customer_unique_id`: Identifica a la persona; permite detectar compras repetidas
- `customer_zip_code_prefix`: Primeros dígitos del código postal
- `customer_city`: Ciudad
- `customer_state`: Estado

**1.4. Products Dataset (`olist_products_dataset.csv`)** 32.951 filas
- `product_id`: Identificador del producto
- `product_category_name`: Categoría (en portugués)
- `product_name_lenght`: Número de caracteres del nombre
- `product_description_lenght`: Número de caracteres de la descripción
- `product_photos_qty`: Número de fotografías
- `product_weight_g`: Peso en gramos
- `product_length_cm`: Largo en cm
- `product_height_cm`: Alto en cm
- `product_width_cm`: Ancho en cm

**1.5. Payments Dataset (`olist_order_payments_dataset.csv`)** 103.886 filas
Pagos de cada pedido. Un pedido puede pagarse con varios métodos.
- `order_id`: Identificador del pedido
- `payment_sequential`: Orden del pago dentro del pedido
- `payment_type`: Método de pago
- `payment_installments`: Número de cuotas
- `payment_value`: Importe del pago (BRL)

**1.6. Calendar (`calendario_festivos_rebajas_brasil_2017_2018.xlsx`)** 50 eventos
Contiene las hojas resumen, calendario 2017, calendario 2018 y 2017_2018 (listado unificado).
- `fecha`: Fecha del evento
- `año`: Año
- `mes`: Mes
- `dia_semana`: Día de la semana
- `¿fin de semana?`: Indica si cae en sábado o domingo
- `nombre_evento`: Nombre del festivo o campaña
- `tipo_evento`: Festivo nacional, fecha conmemorativa o rebajas / comercio
- `notas`: Aclaraciones sobre el evento


#### 2. Limpieza y unión de datos (`2_limpieza_union.ipynb`)
Se eliminan los pedidos de 2016 y los realizados desde el 1 de septiembre de 2018 (periodos con muy pocos registros).
Se unifican las categorías casa_conforto_2 con casa_conforto y eletrodomesticos_2 con eletrodomesticos.


Las tablas se unen mediante order_id, customer_id y product_id.

Al unir artículos y pagos, un mismo pedido puede repetirse en varias filas. Para contar pedidos se usan valores únicos de order_id, y los importes se agregan por pedido antes de unir.

#### 3. Festivos y union final (`3_festivos_union.ipynb`)
Se cruza la fecha de compra (order_purchase_timestamp, sin la hora) con la columna fecha del calendario, para añadir las columns de `nombre_evento` y `tipo_evento`.

#### 4. EDA (`4_eda.ipynb`)
Análisis de la evolución temporal, categorías, regiones, métodos de pago, recurrencia de clientes y efecto de los festivos.



**Principales conclusiones**
Periodo analizado: enero de 2017 a agosto de 2018.
- Las ventas crecen en 2017 y se estabilizan en 2018, con el pico en el Black Friday.
- SP, RJ y MG concentran el 67 % de los pedidos.
- La tarjeta de crédito supone el 78 % del importe pagado.
- Solo un 3 % de los clientes repite compra.
- La categoría con más artículos vendidos es cama_mesa_banho; la de mayor facturación (sin envío), beleza_saude.

En los festivos nacionales se compra menos que en un día sin evento. La media más alta de las fechas de rebajas se debe en gran parte al Black Friday. Es una comparación descriptiva, con pocos días por grupo y sin ajustar por tendencia ni día de la semana.

### 🤝 Contribuciones

Cualquier sugerencia o propuesta de mejora será bienvenida. 

### ✒️ Autor

Marta Botey <br>
 Base de dato de kaagle de Olist: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
 Base de datos festivos: Generada con IA.