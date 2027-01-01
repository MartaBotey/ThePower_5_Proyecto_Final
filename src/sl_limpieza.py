# Tratamiento de datos
import pandas as pd

#Visualización
import matplotlib.pyplot as plt
import seaborn as sns

# Estadística
from scipy import stats


correcciones_customer_city= {
    'embu': 'embu das artes',
    'santa barbara d oeste': 'santa barbara d\'oeste',
    'mogi-mirim': 'mogi mirim',
    'estrela d oeste': 'estrela d\'oeste',
    'palmeira d oeste': 'palmeira d\'oeste',
    'parati': 'paraty',
    'brasopolis': 'brazopolis',
    'piumhii': 'piumhi',
    'dias d avila': 'dias d\'avila',
    'arraial d ajuda': 'arraial d\'ajuda',
    'itapage': 'itapaje',
    'bataipora': 'bataypora',
    'sao jorge do oeste': 'sao jorge d\'oeste',
    'picarras': 'balneario picarras'
}

localidades_df = ['guara', 'taguatinga', 'ceilandia', 'sobradinho', 'santa maria']



def grafico_nulos_por_estado(df):
    """ Muestra los nulos de los pedidos, solo en las columnas que los tienen.
    Este análisis incluye:
    - Porcentaje de nulos por columna
    - Conteo de nulos por estado y columna
    - Mapa de calor con el porcentaje de nulos por estado

    parameters:
    df (pd.DataFrame) : DataFrame de pedidos

    Returns:
    None
    """
    porcentaje = df.isnull().mean() * 100
    columnas = porcentaje[porcentaje > 0].index

    if len(columnas) == 0:
        print('No hay valores nulos.')
        return

    print(porcentaje[columnas].round(2))
    print('------------------')

    nulos = df[columnas].isnull().groupby(df['order_status'])
    print(nulos.sum().T)
    
    plt.figure(figsize=(9, 5))
    sns.heatmap(nulos.mean() * 100, annot=True, fmt='.1f', cmap='Reds')
    plt.title('Porcentaje de nulos por estado del pedido')
    plt.xlabel('')
    plt.ylabel('Estado')
    plt.show()



categorias = ['eletrodomesticos', 'eletrodomesticos_2', 'casa_conforto', 'casa_conforto_2']

def resumen_categorias(df_products, df_items, categorias):
    """ Lista las categorías con variantes y compara el peso y el precio de las indicadas.
    Este análisis incluye:
    - Total de categorías
    - Categorías con variantes
    - Número de productos por categoría comparada
    - Peso mínimo, mediano y máximo
    - Precio mínimo, mediano y máximo
    - Boxplots del peso y del precio (llama la función 'grafico_categorias')

    parameters:
    df_products (pd.DataFrame) : DataFrame de productos
    df_items (pd.DataFrame) : DataFrame de artículos vendidos
    categorias (list) : categorías a comparar
    """
    # Listado de categorías con variantes, agrupadas por la primera palabra
    todas = sorted(df_products['product_category_name'].dropna().unique())
    grupos = {}
    for categoria in todas:
        grupos.setdefault(categoria.split('_')[0], []).append(categoria)

    print(f'Total de categorías: {len(todas)}')
    print('-' * 50)
    print('CON VARIANTES:')
    for prefijo, nombres in grupos.items():
        if len(nombres) > 1:
            print(f'{prefijo}: {", ".join(nombres)}')
    print('-' * 50)
    print(f'COMPARACIÓN DE PESO Y PRECIO: {", ".join(categorias)}:')
    productos = df_products[df_products['product_category_name'].isin(categorias)]

    tabla_peso = productos.groupby('product_category_name').agg(
        productos=('product_id', 'count'),
        peso_min=('product_weight_g', 'min'),
        peso_mediano=('product_weight_g', 'median'),
        peso_max=('product_weight_g', 'max')
    )

    tabla_precio = (
        df_items
        .merge(productos, on='product_id')
        .groupby('product_category_name')
        .agg(
            precio_min=('price', 'min'),
            precio_mediano=('price', 'median'),
            precio_max=('price', 'max')
        )
    )

    display(tabla_peso.join(tabla_precio).round(2))
    grafico_categorias(df_products, df_items, categorias)



def grafico_categorias(df_products, df_items, categorias):
    """ Compara con boxplots el peso y el precio de varias categorías.
    Este análisis incluye:
    - Distribución del peso de los productos por categoría
    - Distribución del precio de los artículos vendidos por categoría

    parameters:
    df_products (pd.DataFrame) : DataFrame de productos
    df_items (pd.DataFrame) : DataFrame de artículos vendidos
    categorias (list) : categorías a comparar
    """
    productos = df_products[df_products['product_category_name'].isin(categorias)]
    ventas = df_items.merge(productos, on='product_id')

    fig, axes = plt.subplots(1, 2, figsize=(14, 5), sharey=True)

    sns.boxplot(data=productos, x='product_weight_g', y='product_category_name',
                order=categorias, log_scale=True, ax=axes[0])
    axes[0].set_title('Peso de los productos (g)')

    sns.boxplot(data=ventas, x='price', y='product_category_name',
                order=categorias, log_scale=True, ax=axes[1])
    axes[1].set_title('Precio de los artículos vendidos')

    for ax in axes:
        ax.set_xlabel('')
        ax.set_ylabel('')

    plt.tight_layout()
    plt.show()



def unificar_categorias(df_products):
    """ Une las categorías que son variantes de una misma.
    Este análisis incluye:
    - Unificación de las categorías que empiezan igual

    parameters:
    df_products (pd.DataFrame) : DataFrame de productos

    Returns:
    pd.DataFrame : copia con las categorías unificadas
    """
    prefijos = ['livros', 'moveis', 'fashion', 'construcao_ferramentas',
                'telefonia', 'alimentos', 'artes', 'artigos', 'portateis', 'casa_conforto', 'eletrodomesticos']

    df = df_products.copy()
    for prefijo in prefijos:
        coincide = df['product_category_name'].str.startswith(prefijo, na=False)
        df.loc[coincide, 'product_category_name'] = prefijo

    return df



def auditar_peso(df_products, df_items):
    """ Revisa los productos sin peso válido antes de imputarlo.
    Este análisis incluye:
    - Conteo de pesos 0 y nulos
    - Productos afectados y sus líneas vendidas
    - Tabla de las categorías afectadas, con mediana y media
    - Correlación de Spearman entre peso y flete
    - Gráfico de dispersión del peso frente al flete

    parameters:
    df_products (pd.DataFrame) : DataFrame de productos
    df_items (pd.DataFrame) : DataFrame de artículos vendidos
    """
    es_cero = df_products['product_weight_g'] == 0
    es_nulo = df_products['product_weight_g'].isna()
    anomalos = df_products.loc[es_cero | es_nulo, ['product_id', 'product_category_name', 'product_weight_g']].copy()
    lineas = df_items['product_id'].value_counts()
    anomalos['lineas_vendidas'] = anomalos['product_id'].map(lineas).fillna(0).astype(int)

    print('-' * 50)
    print('1. PRODUCTOS SIN PESO VÁLIDO')
    print(f'Peso 0: {es_cero.sum()} | Peso nulo: {es_nulo.sum()}')
    print(f'Líneas vendidas afectadas: {anomalos["lineas_vendidas"].sum()}')
    display(anomalos.reset_index(drop=True))

    productos = df_products.copy()
    productos['product_weight_g'] = productos['product_weight_g'].mask(es_cero)
    resumen = (
        productos[productos['product_category_name'].isin(anomalos['product_category_name'])]
        .groupby('product_category_name')['product_weight_g']
        .agg(total='size', con_peso='count', mediana='median', media='mean')
    )
    resumen['nulos'] = resumen['total'] - resumen['con_peso']

    print('-' * 50)
    print('2. PESO EN LAS CATEGORÍAS AFECTADAS')
    display(resumen.round(1))

    datos = df_items[['product_id', 'freight_value']].merge(
        productos[['product_id', 'product_weight_g']], on='product_id'
    ).dropna()
    resultado = stats.spearmanr(datos['product_weight_g'], datos['freight_value'])
    fuerza = abs(resultado.statistic)
    nivel = 'débil' if fuerza < 0.3 else 'moderada' if fuerza < 0.6 else 'fuerte'
    sentido = 'positiva' if resultado.statistic > 0 else 'negativa'

    print('-' * 50)
    print('3. CORRELACIÓN DE SPEARMAN: PESO Y FLETE')
    print(f'Líneas analizadas: {len(datos)}')
    print(f'rho = {resultado.statistic:.2f} | p = {resultado.pvalue:.3g}')
    print(f'Relación {sentido} {nivel}')

    print('-' * 50)
    print('4. GRÁFICO DE PESO FRENTE A FLETE')
    muestra = datos.sample(min(5000, len(datos)), random_state=42)
    plt.figure(figsize=(8, 5))
    plt.scatter(muestra['product_weight_g'], muestra['freight_value'], alpha=0.3)
    plt.xscale('log')
    plt.xlabel('Peso en gramos (escala logarítmica)')
    plt.ylabel('Flete')
    plt.show()



def imputar_peso_mediana(df_products):
    """ Imputa el peso que falta con la mediana de su categoría.
    Este análisis incluye:
    - Conversión de los pesos 0 en nulos
    - Imputación con la mediana de la categoría
    - Mediana global para los productos sin categoría

    parameters:
    df_products (pd.DataFrame) : DataFrame de productos

    Returns:
    pd.DataFrame : copia con el peso imputado
    """
    df = df_products.copy()
    df['product_weight_g'] = df['product_weight_g'].mask(df['product_weight_g'] == 0)

    mediana_global = df['product_weight_g'].median()
    con_categoria = df[df['product_category_name'] != 'sin_categoria']
    medianas = con_categoria.groupby('product_category_name')['product_weight_g'].median()

    imputacion = df['product_category_name'].map(medianas).fillna(mediana_global)
    df['product_weight_g'] = df['product_weight_g'].fillna(imputacion)

    return df



def unir_tablas(df1, df2, columna, tipo="left", validacion=None):
    """ Une dos DataFrames mediante una columna común.

    Parámetros:
        df1: DataFrame principal.
        df2: DataFrame que queremos incorporar.
        columna: Columna común entre ambos.
        tipo: Tipo de unión (left, right, inner, outer).
        validacion: Tipo de relación entre las tablas.

    Retorna:
        DataFrame resultante de la unión.
    """

    df_unido = pd.merge(
        df1,
        df2,
        on=columna,
        how=tipo,
        validate=validacion
    )

    return df_unido



def eda_preliminar_merged (df):
    """ Realiza un análisis exploratorio preliminar del dataFrame dado.
    Este análisis incluye:
    - Muestra aleatoria de 5 filas del DataFrame
    - Dimensiones del DataFrame
    - Información general del DataFrame (tipo de datos, nulos,..)
    - Porcentaje de valors nulos por columna
    - Conteo de filas duplicadas
    - Estadísticas numéricas sin ningun ajuste de valores y sin tener en cuenta los valores str
    - Frecuencia de categorías clave (top 15 y únicos)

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

    print('----------------------')
    print('CATEGORÍAS CLAVE (top 15)')
    cols_revisar = ['order_status', 'customer_state', 'product_category_name', 'tipo_evento']
    for col in cols_revisar:
        if col in df.columns:
            if col == 'tipo_evento':
                serie = df.drop_duplicates('order_id')[col]
                etiqueta = 'únicos por pedido'
            else:
                serie = df[col]
                etiqueta = 'únicos por artículo'

            print(f"\n--- {col} ({serie.nunique(dropna=False)} {etiqueta}) ---")
            print(serie.value_counts(dropna=False).head(15))