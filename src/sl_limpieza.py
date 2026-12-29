# Tratamiento de datos
import pandas as pd

#Visualización
import matplotlib.pyplot as plt
import seaborn as sns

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
    """ Compara el peso y el precio de las categorías indicadas.
    Este análisis incluye:
    - Número de productos por categoría
    - Peso mínimo, mediano y máximo
    - Precio mínimo, mediano y máximo

    parameters:
    df_products (pd.DataFrame) : DataFrame de productos
    df_items (pd.DataFrame) : DataFrame de artículos vendidos
    categorias (list) : categorías a comparar

    Returns:
    pd.DataFrame : una fila por categoría
    """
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

    return tabla_peso.join(tabla_precio).round(2)



def grafico_categorias(df_products, df_items, categorias):
    """ Compara con boxplots el peso y el precio de varias categorías.
    Este análisis incluye:
    - Distribución del peso de los productos por categoría
    - Distribución del precio de los artículos vendidos por categoría

    parameters:
    df_products (pd.DataFrame) : DataFrame de productos
    df_items (pd.DataFrame) : DataFrame de artículos vendidos
    categorias (list) : categorías a comparar

    Returns:
    None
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