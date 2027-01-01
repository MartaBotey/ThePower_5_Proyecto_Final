# Tratamiento de datos
import pandas as pd
import numpy as np

#Visualización
import matplotlib.pyplot as plt

# Estadística
from scipy import stats


def grafico_ventas_mensuales(df):
    """ Muestra la evolución mensual de los pedidos y los ingresos.
    Este análisis incluye:
    - Número de pedidos distintos por mes
    - Ingresos por productos por mes (sin flete)

    parameters:
    df (pd.DataFrame) : DataFrame con una fila por artículo vendido

    Returns:
    pd.DataFrame : pedidos e ingresos por mes
    """
    mes = pd.to_datetime(df['order_purchase_timestamp']).dt.to_period('M').astype(str)

    resumen = df.groupby(mes).agg(
        pedidos=('order_id', 'nunique'),
        ingresos=('price', 'sum')
    )

    fig, axes = plt.subplots(2, 1, figsize=(12, 7), sharex=True)

    axes[0].plot(resumen.index, resumen['pedidos'], marker='o')
    axes[0].set_title('Pedidos por mes')

    axes[1].plot(resumen.index, resumen['ingresos'], marker='o', color='green')
    axes[1].set_title('Ingresos por productos por mes')

    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

    return resumen



def grafico_categorias_ventas(df, n=10):
    """ Muestra las categorías con más ventas.
    Este análisis incluye:
    - Unidades vendidas por categoría
    - Ingresos por categoría (sin flete)
    - Precio medio por categoría

    parameters:
    df (pd.DataFrame) : DataFrame con una fila por artículo vendido
    n (int) : número de categorías a mostrar

    Returns:
    pd.DataFrame : unidades, ingresos y precio medio por categoría
    """
    resumen = df.groupby('product_category_name').agg(
        unidades=('order_item_id', 'count'),
        ingresos=('price', 'sum')
    )
    # Calcular precio medio evitando división entre cero
    resumen['precio_medio'] = (
        resumen['ingresos'] / resumen['unidades'].replace(0, np.nan)
    ).round(2)

    # Ordenar antes de calcular el top para que head(5) y head(10) sean exactos
    resumen = resumen.sort_values('ingresos', ascending=False)
    total = df['price'].sum()
    if total > 0:
        print(f'Top 5: {resumen["ingresos"].head(5).sum() / total:.1%}')
        print(f'Top 10: {resumen["ingresos"].head(10).sum() / total:.1%}')
    else:
        print('Top 5: n/a (ingresos totales = 0)')
        print('Top 10: n/a (ingresos totales = 0)')

    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    resumen['unidades'].nlargest(n).sort_values().plot.barh(ax=axes[0])
    axes[0].set_title(f'Top {n} por unidades')

    resumen['ingresos'].nlargest(n).sort_values().plot.barh(ax=axes[1], color='green')
    axes[1].set_title(f'Top {n} por ingresos')

    for ax in axes:
        ax.set_ylabel('')

    plt.tight_layout()
    plt.show()

    return resumen.round(2)



def grafico_ventas_geografia(df, n=10):
    """ Muestra los estados y ciudades con más pedidos.
    Este análisis incluye:
    - Pedidos, ingresos, flete medio y porcentaje de pedidos por estado
    - Gráfico de los estados y ciudades con más pedidos

    parameters:
    df (pd.DataFrame) : DataFrame con una fila por artículo vendido
    n (int) : número de estados y ciudades a mostrar

    Returns:
    pd.DataFrame : resumen por estado
    """
    estados = df.groupby('customer_state').agg(
        pedidos=('order_id', 'nunique'),
        ingresos=('price', 'sum'),
        flete_medio=('freight_value', 'mean')
    ).sort_values('pedidos', ascending=False)
    estados['%_pedidos'] = estados['pedidos'] / estados['pedidos'].sum() * 100
    estados['%_ingresos'] = estados['ingresos'] / estados['ingresos'].sum() * 100
    estados['ingreso_medio'] = estados['ingresos'] / estados['pedidos']
    ciudades = df.groupby(['customer_state', 'customer_city'])['order_id'].nunique()

    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    estados['pedidos'].head(n).sort_values().plot.barh(ax=axes[0])
    axes[0].set_title(f'Top {n} estados por pedidos')

    ciudades.nlargest(n).sort_values().plot.barh(ax=axes[1], color='green')
    axes[1].set_title(f'Top {n} ciudades por pedidos')

    for ax in axes:
        ax.set_ylabel('')

    plt.tight_layout()
    plt.show()

    return estados.round(2)



def grafico_pagos(df):
    """Muestra cómo se pagan los pedidos.
    Este análisis incluye:
    - Importe pagado por tipo de pago
    - Número de pedidos según las cuotas máximas
    - Proporción de pagos en una cuota vs. a plazos y mediana del importe por cuota

    Parameters:
    df (pd.DataFrame) : DataFrame con una fila por artículo vendido

    Returns:
    pd.DataFrame : importe y porcentaje por tipo de pago
    """
    pedidos = df.drop_duplicates('order_id')  # los pagos se repiten en cada artículo

    print(f'Una cuota: {(pedidos["max_cuotas"] == 1).mean():.1%}')
    print(f'A plazos: {(pedidos["max_cuotas"] > 1).mean():.1%}')
    print('Relación entre cuotas e importe (mediana):')
    print(pedidos.groupby('max_cuotas')['total_pagado'].median().round(2))

    importe = pedidos[['credit_card', 'boleto', 'voucher', 'debit_card']].sum()
    importe = importe.sort_values(ascending=False)

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    (importe / 1_000_000).plot.bar(ax=axes[0], rot=0)
    axes[0].set_title('Importe por tipo de pago (millones)')

    cuotas = pedidos['max_cuotas'].astype(int).clip(upper=11).value_counts().sort_index()
    cuotas.index = [str(c) if c <= 10 else '+10' for c in cuotas.index]

    cuotas.plot.bar(ax=axes[1], color='green', rot=0)
    axes[1].set_title('Pedidos según número de cuotas')
    axes[1].set_xlabel('')

    plt.tight_layout()
    plt.show()

    return pd.DataFrame({
        'importe': importe,
        'porcentaje': importe / importe.sum() * 100
    }).round(2)



def grafico_ventas_eventos(df, df_calendario):
    """ Compara los pedidos diarios según el tipo de día.
    Este análisis incluye:
    - Número de pedidos de cada día del periodo, incluidos los días sin ventas
    - Media y mediana de pedidos diarios por tipo de día
    - Media de pedidos diarios de cada evento

    parameters:
    df (pd.DataFrame) : DataFrame con una fila por artículo vendido
    df_calendario (pd.DataFrame) : calendario con 'fecha', 'nombre_evento' y 'tipo_evento'

    Returns:
    pd.DataFrame : media de pedidos diarios por evento
    """
    dias = df.groupby('fecha')['order_id'].nunique()
    dias = dias.reindex(pd.date_range('2017-01-01', '2018-08-31'), fill_value=0)
    dias = dias.to_frame('pedidos')

    # Los eventos se toman del calendario, haya ventas o no
    dias = dias.join(df_calendario.set_index('fecha')[['nombre_evento', 'tipo_evento']])
    dias['tipo_evento'] = dias['tipo_evento'].fillna('dia normal')

    tipos = dias.groupby('tipo_evento')['pedidos'].agg(['count', 'mean', 'median'])
    print(tipos.round(1))

    eventos = dias.groupby('nombre_evento')['pedidos'].mean().sort_values(ascending=False)

    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    tipos['mean'].sort_values().plot.barh(ax=axes[0])
    axes[0].set_title('Media de pedidos diarios por tipo de día')

    eventos.head(10).sort_values().plot.barh(ax=axes[1], color='green')
    axes[1].set_title('Top 10 eventos por pedidos diarios')

    for ax in axes:
        ax.set_ylabel('')

    plt.tight_layout()
    plt.show()

    return eventos.to_frame('pedidos_diarios').round(1)



def grafico_entregas(df):
    """Analiza el tiempo de entrega de los pedidos.
    Este análisis incluye:
    - Días desde la compra hasta la entrega
    - Porcentaje de pedidos entregados con retraso
    - Días medios de entrega por estado

    Parameters:
    df (pd.DataFrame) : DataFrame con una fila por artículo vendido

    Returns:
    pd.DataFrame : pedidos, días medios y porcentaje de retraso (%_retraso) por estado
    """
    pedidos = df.drop_duplicates('order_id').copy()
    pedidos['dias_entrega'] = (
        pedidos['order_delivered_customer_date'] - pedidos['order_purchase_timestamp']
    ).dt.days
    # Se comparan solo las fechas, porque la estimada no tiene hora
    pedidos['retraso'] = (
        pedidos['order_delivered_customer_date'].dt.normalize()
        > pedidos['order_estimated_delivery_date']
    )

    print(f'Media: {pedidos["dias_entrega"].mean():.1f} días')
    print(f'Mediana: {pedidos["dias_entrega"].median():.0f} días')
    print(f'Con retraso: {pedidos["retraso"].mean():.1%}')

    estados = pedidos.groupby('customer_state').agg(
        pedidos=('order_id', 'count'),
        dias_medios=('dias_entrega', 'mean'),
        pct_retraso=('retraso', 'mean')
    )
    estados['%_retraso'] = estados.pop('pct_retraso') * 100

    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    pedidos['dias_entrega'].clip(upper=60).plot.hist(bins=60, ax=axes[0])
    axes[0].set_title('Días de entrega (60 = 60 o más)')

    estados['dias_medios'].sort_values().plot.barh(ax=axes[1], color='green')
    axes[1].set_title('Días medios de entrega por estado')
    axes[1].set_ylabel('')

    plt.tight_layout()
    plt.show()

    return estados.sort_values('dias_medios', ascending=False).round(1)



def grafico_gasto_pedido(df):
    """ Analiza cuánto se gasta en cada pedido.
    Este análisis incluye:
    - Ticket medio y mediano (productos más flete)
    - Histograma del importe pagado por pedido

    parameters:
    df (pd.DataFrame) : DataFrame con una fila por artículo vendido

    Returns:
    None
    """
    gasto = df.drop_duplicates('order_id')['total_pagado']

    print(f'Ticket medio: {gasto.mean():.2f}')
    print(f'Ticket mediano: {gasto.median():.2f}')

    plt.figure(figsize=(10, 5))
    gasto.clip(upper=500).plot.hist(bins=50)
    plt.title('Importe pagado por pedido (500 = 500 o más)')
    plt.ylabel('Pedidos')
    plt.show()



def grafico_clientes_repiten(df):
    """ Muestra cuántos clientes repiten compra.
    Este análisis incluye:
    - Clientes con 1, 2 o 3 o más pedidos
    - Porcentaje de clientes que repiten

    parameters:
    df (pd.DataFrame) : DataFrame con una fila por artículo vendido

    Returns:
    None
    """
    pedidos = df.groupby('customer_unique_id')['order_id'].nunique()

    grupos = pedidos.clip(upper=3).value_counts().sort_index()
    grupos.index = [str(n) if n < 3 else '3 o más' for n in grupos.index]

    print(grupos.to_string())
    print(f'Clientes que repiten: {(pedidos > 1).mean():.1%}')

    ax = grupos.plot.bar(figsize=(8, 5), rot=0)
    ax.bar_label(ax.containers[0])  # muestra la cifra sobre cada barra
    ax.set_title('Clientes según número de pedidos')
    plt.show()



def analisis_importe(df):
    """ Describe la distribución del importe por pedido.
    Este análisis incluye:
    - Media, mediana y cuartiles
    - Outliers según el rango intercuartílico
    - Boxplot del importe

    parameters:
    df (pd.DataFrame) : DataFrame con una fila por artículo vendido

    Returns:
    None
    """
    gasto = df.drop_duplicates('order_id')['total_pagado']
    q1, q3 = gasto.quantile([0.25, 0.75])
    limite = q3 + 1.5 * (q3 - q1)

    print(gasto.describe().round(2))
    print(f'Límite de outliers: {limite:.2f}')
    print(f'Outliers: {(gasto > limite).sum()} ({(gasto > limite).mean():.1%})')

    plt.figure(figsize=(12, 3))
    plt.boxplot(gasto, vert=False)
    plt.xscale('log')
    plt.title('Importe por pedido (escala logarítmica)')
    plt.show()



def test_eventos(df, df_calendario):
    """ Compara los pedidos diarios según el tipo de día.
    Este análisis incluye:
    - Kruskal-Wallis entre los cuatro tipos de día
    - Mann-Whitney de cada tipo de evento frente a los días normales

    parameters:
    df (pd.DataFrame) : DataFrame con una fila por artículo vendido
    df_calendario (pd.DataFrame) : calendario con 'fecha' y 'tipo_evento'

    Returns:
    None
    """
    dias = df.groupby('fecha')['order_id'].nunique()
    dias = dias.reindex(pd.date_range('2017-01-01', '2018-08-31'), fill_value=0)
    tipo = df_calendario.set_index('fecha')['tipo_evento'].reindex(dias.index).fillna('dia normal')
    grupos = {nombre: valores for nombre, valores in dias.groupby(tipo)}

    print(dias.groupby(tipo).agg(['count', 'mean', 'median']).round(1))
    print(f'Kruskal-Wallis p = {stats.kruskal(*grupos.values()).pvalue:.3f}')

    for nombre, valores in grupos.items():
        if nombre != 'dia normal':
            p = stats.mannwhitneyu(valores, grupos['dia normal']).pvalue
            print(f'{nombre} vs dia normal: p = {p:.3f}')



def correlacion_flete(df, df_products):
    """ Mide la relación del flete con el peso y el precio.
    Este análisis incluye:
    - Líneas analizadas en cada correlación
    - Correlación de Spearman entre flete y peso, y entre flete y precio
    - Valor p de cada correlación

    parameters:
    df (pd.DataFrame) : DataFrame con una fila por artículo vendido
    df_products (pd.DataFrame) : DataFrame de productos

    Returns:
    None
    """
    datos = df[['product_id', 'price', 'freight_value']].merge(
        df_products[['product_id', 'product_weight_g']], on='product_id', how='left'
    )
    datos['product_weight_g'] = datos['product_weight_g'].mask(datos['product_weight_g'] == 0)

    for columna in ['product_weight_g', 'price']:
        pares = datos[['freight_value', columna]].dropna()
        resultado = stats.spearmanr(pares['freight_value'], pares[columna])
        p = 'p < 0,001' if resultado.pvalue < 0.001 else f'p = {resultado.pvalue:.3f}'

        print('-' * 50)
        print(f'Flete y {columna}')
        print(f'Líneas analizadas: {len(pares)}')
        print(f'rho = {resultado.statistic:.2f} | {p}')



def asociacion_pago_estado(df):
    """ Mide la asociación entre el método de pago y el estado del cliente.
    Este análisis incluye:
    - Método de pago principal de cada pedido (el de mayor importe)
    - Prueba chi-cuadrado y V de Cramér

    parameters:
    df (pd.DataFrame) : DataFrame con una fila por artículo vendido

    Returns:
    None
    """
    pedidos = df.drop_duplicates('order_id')
    metodo = pedidos[['boleto', 'credit_card', 'debit_card', 'voucher']].idxmax(axis=1)
    tabla = pd.crosstab(pedidos['customer_state'], metodo)

    chi2, p, gl, esperadas = stats.chi2_contingency(tabla)
    v = np.sqrt(chi2 / (tabla.values.sum() * (min(tabla.shape) - 1)))

    print(f'Chi-cuadrado = {chi2:.1f}, p = {p:.3g}, V de Cramér = {v:.3f}')