# Tratamiento de datos
import pandas as pd

def eda_preliminar (df):
    """ Realiza un análisis exploratorio preliminar del dataFrame dado.
    Este análisis incluye:
    - Muestra aleatoria de 5 filas del DataFrame
    - Dimensiones del DataFrame
    - Información general del DataFrame (tipo de datos, nulos,..)
    - Porcentaje de valors nulos por columna
    - Conteo de filas duplicadas
    - Estadísticas numéricas sin ningun ajuste de valores y sin tener en cuenta los valores str

    parameters:
    df (pd.DataFrame) : DataFrame a analizar
    """
    display(df.sample(5)) #muestra de 5 columnas aleatorias

    print('----------------------')
    print('DIMENSIONES')
    print(f'Nuestro conjunto de datos presenta un total de {df.shape[0]} filas y {df.shape[1]} columnas.')
   
    print('----------------------')
    print ('INFO')
    display(df.info())

    print('----------------------')
    print ('NULOS ') # detectar unicamente los valores nulos (€ y cantidad)
    nulos = pd.DataFrame({"Cantidad": df.isnull().sum(), "Porcentaje (%)": (df.isnull().mean() * 100).round(2)})
    # Mostrar únicamente las columnas con valores nulos
    nulos = nulos[nulos["Cantidad"] > 0]
    display(nulos)

    print('----------------------')
    print ('DUPLICADOS')
    print(f'Tenemos un total de {df.duplicated().sum()} duplicados')

    print('----------------------')
    print ('ESTADÍSTICOS NUMÉRICAS')
    display(df.describe().T) #.T para invertir filas/columnas



def revisar_pedidos(df):
    """ Comprueba la coherencia de los estados y las fechas de los pedidos.
    Este análisis incluye:
    - Conteo de pedidos por estado
    - Entregados sin fecha de entrega y no entregados con fecha
    - Fechas en un orden incoherente
    - Conteo de pedidos por mes de compra

    parameters:
    df (pd.DataFrame) : DataFrame de pedidos
    """
    compra = pd.to_datetime(df['order_purchase_timestamp'])
    aprobado = pd.to_datetime(df['order_approved_at'])
    transportista = pd.to_datetime(df['order_delivered_carrier_date'])
    cliente = pd.to_datetime(df['order_delivered_customer_date'])
    entregado = df['order_status'] == 'delivered'

    print(df['order_status'].value_counts().to_string())
    print(f'Entregados sin fecha de entrega: {(entregado & cliente.isna()).sum()}')
    print(f'No entregados con fecha de entrega: {(~entregado & cliente.notna()).sum()}')
    print(f'Al transportista antes de aprobarse: {(transportista < aprobado).sum()}')
    print(f'Al cliente antes que al transportista: {(cliente < transportista).sum()}')
    print(compra.dt.to_period('M').value_counts().sort_index().to_string())



columnas_descripcion  = ['product_category_name', 'product_name_lenght', 'product_description_lenght', 'product_photos_qty']
columnas_medidas = ['product_weight_g', 'product_length_cm', 'product_height_cm', 'product_width_cm']

def contar_filas_vacias(df, columnas):
    """ Cuenta las filas vacías en las columnas indicadas.
    Este análisis incluye:
    - Filas con todas las columnas vacías
    - Filas con al menos una columna vacía

    parameters:
    df (pd.DataFrame) : DataFrame a analizar
    columnas (list) : columnas a revisar
    """
    nulos = df[columnas].isnull()

    print(f'Columnas revisadas: {", ".join(columnas)}')
    print(f'Filas con todas vacías: {nulos.all(axis=1).sum()}')
    print(f'Filas con al menos una vacía: {nulos.any(axis=1).sum()}')



def auditar_peso_y_ventas(
    df_products: pd.DataFrame,
    df_items: pd.DataFrame,
    df_orders: pd.DataFrame,
    col_peso: str = 'product_weight_g',
    incluir_cero_en_ventas: bool = False,
) -> pd.DataFrame:
    """Audita pesos 0/nulos, muestra ventas afectadas y devuelve la tabla anómala.

    Parameters:
    df_products (pd.DataFrame) : DataFrame de productos
    df_items (pd.DataFrame) : DataFrame de artículos/líneas de pedido
    df_orders (pd.DataFrame) : DataFrame de pedidos con order_status
    col_peso (str) : Columna de peso (por defecto 'product_weight_g')
    incluir_cero_en_ventas (bool) : Si True, audita ventas de 0 + nulos;
        si False, solo nulos (como tu consulta original)
    
    Returns:
    pd.DataFrame con los productos cuyo peso es 0 o nulo
    """
    es_cero = df_products[col_peso] == 0
    es_nulo = df_products[col_peso].isna()
    mascara_anomalia = es_cero | es_nulo

    peso_cero_nulo = df_products.loc[mascara_anomalia].assign(
        motivo_peso=lambda d: d[col_peso].isna().map({True: 'nulo', False: 'cero'})
    )

    print(f'Peso 0: {es_cero.sum()}')
    print(f'Peso nulo: {es_nulo.sum()}')
    print(f'Total (0 o nulo): {mascara_anomalia.sum()}')

    mascara_ventas = mascara_anomalia if incluir_cero_en_ventas else es_nulo
    ids = df_products.loc[mascara_ventas, 'product_id']
    ventas = df_items[df_items['product_id'].isin(ids)]
    orders_unicos = df_orders[['order_id', 'order_status']].drop_duplicates('order_id')
    ventas_estado = ventas.merge(orders_unicos, on='order_id', how='left')

    print(f'Líneas vendidas: {len(ventas)}')
    print(ventas_estado['order_status'].value_counts(dropna=False).to_string())

    return peso_cero_nulo




def ver_cp_dudosos(df):
    """ Muestra los códigos postales asociados a más de un nombre de ciudad.
    Este análisis incluye:
    - Conteo de códigos postales con más de una ciudad
    - Lista de los nombres de ciudad de cada uno de esos códigos

    parameters:
    df (pd.DataFrame) : DataFrame de clientes
    """
    nombres_por_cp = df.groupby('customer_zip_code_prefix')['customer_city'].unique()
    cp_dudosos = nombres_por_cp[nombres_por_cp.str.len() > 1]

    print(f'Hay {len(cp_dudosos)} cp dudosos.')
    print(cp_dudosos.to_string())



ciudades = ['guara', 'taguatinga', 'ceilandia', 'sobradinho']
cp_revisar = [71065, 71937, 71939, 71950, 72270, 72507, 73060]

def ver_ciudades_repetidas(df, n=10):
    """ Muestra los nombres de ciudad presentes en más de un estado.
    Este análisis incluye:
    - Conteo de nombres de ciudad presentes en varios estados
    - Las n ciudades presentes en más estados

    parameters:
    df (pd.DataFrame) : DataFrame de clientes
    n (int) : número de ciudades a mostrar
    """
    estados_por_ciudad = df.groupby('customer_city')['customer_state'].nunique()
    ciudades_repetidas = estados_por_ciudad[estados_por_ciudad > 1].sort_values(ascending=False)

    print(f'Hay {len(ciudades_repetidas)} nombres de ciudad en más de un estado.')
    print(ciudades_repetidas.head(n).to_string())