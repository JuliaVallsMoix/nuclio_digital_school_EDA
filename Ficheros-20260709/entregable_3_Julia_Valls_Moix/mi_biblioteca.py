# Librerías estándar
import os
import warnings

# Manipulación de datos
import pandas as pd
import numpy as np

# Visualización de datos
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import matplotlib.colors as mcolors
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots


# Análisis de nulos
import missingno as msno

# Estadística
import scipy.stats as stats

# Configuración de warnings
warnings.filterwarnings('ignore')

import pandas as pd
import os

import unicodedata
import re

import unicodedata
import re
import pandas as pd

def limpiar_texto_df(df):
    """
    Limpia columnas de tipo texto en un DataFrame:
    - Convierte a minúsculas
    - Elimina tildes
    - Elimina espacios al inicio y final
    - Reduce múltiples espacios a uno solo
    - Sustituye valores nulos por -999
    
    Args:
        df (pd.DataFrame): DataFrame a limpiar
    
    Returns:
        pd.DataFrame: DataFrame limpio
    """
    
    df = df.copy()
    
    for col in df.columns:
        
        # Sustituir nulos directamente
        df[col] = df[col].fillna(-999)
        
        # Solo limpiar texto si es string
        if df[col].dtype == 'object':
            df[col] = df[col].apply(lambda x: _limpiar_texto(x))
    
    return df


def _limpiar_texto(x):
    """Función auxiliar para limpiar un valor individual"""
    
    if not isinstance(x, str):
        return x
    
    # limpiar espacios
    x = x.strip()
    
    # pasar a minúsculas
    x = x.lower()
    
    # quitar tildes
    x = unicodedata.normalize('NFKD', x)\
                  .encode('ascii', 'ignore')\
                  .decode('utf-8')
    
    # eliminar espacios múltiples
    x = re.sub(r'\s+', ' ', x)
    
    return x

def cargar_datos_carpeta(folder, patron=None):
    """
    Carga automáticamente los ficheros de una carpeta en un diccionario.

    Args:
        folder (str): ruta de la carpeta
        patron (str, optional): filtro para nombres de fichero (ej: '03_')

    Returns:
        dict: diccionario {clave: DataFrame}
    """
    lista_ficheros = os.listdir(folder)

    lista_files = [
        file for file in lista_ficheros
        if (patron is None or patron in file)
        and (file.endswith('.csv') or file.endswith('.xlsx'))
    ]

    dict_datos = {}

    for file in lista_files:
        clave = os.path.splitext(file)[0]  # nombre sin extensión
        folder_file = os.path.join(folder, file)

        if file.endswith('.xlsx'):
            df = pd.read_excel(folder_file)
        else:
            df = pd.read_csv(folder_file)

        dict_datos[clave] = df

    return dict_datos

def exploracion_inicial(df):
    """
    Realiza una exploración inicial de un DataFrame y muestra información clave.

    Parámetros:
    df (pd.DataFrame): El DataFrame a explorar.
    tipo (str, opcional): El tipo de exploración. 'simple' muestra menos detalles.

    Imprime:
    Información relevante sobre el DataFrame, incluyendo filas, columnas, tipos de datos,
    estadísticas descriptivas, y valores nulos.
    """


    # Información básica sobre el DataFrame
    num_filas, num_columnas = df.shape
    print(f"¿Cuántas filas y columnas hay en el conjunto de datos?")
    print(f"\tHay {num_filas:,} filas y {num_columnas:,} columnas.")
    print('#' * 90)


    # Exploración completa
    print("¿Cuáles son las primeras cinco filas del conjunto de datos?")
    display(df.head())
    print('-' * 100)

    print("¿Cuáles son las últimas cinco filas del conjunto de datos?")
    display(df.tail())
    print('-' * 100)

    try:
        print("¿Cómo puedes obtener una muestra aleatoria de filas del conjunto de datos?")
        display(df.sample(n=int(len(df)/2)))
        print('-' * 100)
    except:
        pass

    print("¿Cuáles son las columnas del conjunto de datos?")
    print("\n".join(f"\t- {col}" for col in df.columns))
    print('-' * 100)

    print("¿Cuál es el tipo de datos de cada columna?")
    print(df.dtypes)
    print('-' * 100)

    print("¿Cuántas columnas hay de cada tipo de datos?")
    print(df.dtypes.value_counts())
    print('-' * 100)

    print("¿Cómo podríamos obtener información más completa sobre la estructura y el contenido del DataFrame?")
    print(df.info())
    print('-' * 100)

    print("¿Cuántos valores únicos tiene cada columna?")
    print(df.nunique())
    print('-' * 100)

    print("¿Cuáles son los valores únicos de cada columna?")
    df_valores_unicos = pd.DataFrame(df.apply(lambda x: x.unique()))
    display(df_valores_unicos)
    print('-' * 100)

    print("¿Cuáles son las estadísticas descriptivas básicas de todas las columnas?")
    display(df.describe(include='all').fillna(''))
    print('-' * 100)

    print("¿Cuántos valores nulos hay en cada columna del DataFrame?")
    display(df.isnull().sum())
    print('-' * 100)

    print("¿Cuál es el porcentaje de valores nulos por columna, ordenado de mayor a menor?")
    df_nulos = df.isnull().sum().div(len(df)).mul(100).round(2).reset_index().rename(columns = {'index': 'Col', 0: 'pct'})
    df_nulos = df_nulos.sort_values(by = 'pct', ascending=False).reset_index(drop = True)
    display(df_nulos)
    print('-' * 100)

    print("## Valores nulos: Visualización")
    msno.bar(df, figsize = (6, 3), fontsize= 9)
    plt.show()
    print('-' * 100)

    print("## Visualización de patrones en valores nulos")
    msno.matrix(df, figsize = (6, 3), fontsize= 9, sparkline = False)
    plt.show()
    print('-' * 100)

    print("## ¿Hay alguna fila completa duplicada (identica)?")
    n_duplicados = df.duplicated().sum()
    print(f'Hay {n_duplicados} duplicados identicos.')

    #df.duplicated(subset = [])
    print('-' * 100)

    '''
    msno.heatmap(df, figsize = (6, 3), fontsize= 9)
    plt.show()
    print('-' * 100)
    '''
    print('#' * 90)

def conversion_fechas(df):
    col_date = [col for col in df.columns.tolist() if 'date' in col]

    if len(col_date) == 0:
        pass
    else:
        for col in col_date:
            print(col)
            df[col] = pd.to_datetime(df[col], format = 'mixed')
    return df

import pandas as pd
import numpy as np

def gestionar_nulos(df, modo='identificar', columnas=None, valor_fijo='null', metrica='media'):
    """
    Función para identificar o imputar valores nulos en un DataFrame.
    
    Parámetros:
    -----------
    df : pandas.DataFrame
        El DataFrame a analizar o transformar.
    modo : str, opcional (por defecto 'identificar')
        'identificar' : Muestra el conteo y porcentaje de nulos por columna.
        'imputar_valor' : Reemplaza los nulos con un valor fijo (ej. 'null' o 0).
        'imputar_metrica' : Reemplaza los nulos con la media o mediana (solo columnas numéricas).
    columnas : list, opcional (por defecto None)
        Lista de columnas específicas a las que aplicar la imputación. Si es None, se aplica a todo el df.
    valor_fijo : cualquier tipo, opcional (por defecto 'null')
        El valor que se usará si el modo es 'imputar_valor'.
    metrica : str, opcional (por defecto 'media')
        'media' o 'mediana'. Se usa si el modo es 'imputar_metrica'.
        
    Retorna:
    --------
    pandas.DataFrame
        Un DataFrame resumen si el modo es 'identificar', o una copia del DataFrame transformado.
    """
    # Hacer una copia para no modificar el DataFrame original por referencia
    df_copia = df.copy()
    
    # Determinar sobre qué columnas vamos a trabajar
    columnas_a_procesar = columnas if columnas is not None else df_copia.columns

    if modo == 'identificar':
        total_nulos = df_copia[columnas_a_procesar].isnull().sum()
        porcentaje_nulos = (df_copia[columnas_a_procesar].isnull().sum() / len(df_copia)) * 100
        
        resumen_nulos = pd.DataFrame({
            'Casos Nulos': total_nulos,
            'Porcentaje (%)': porcentaje_nulos.round(2)
        })
        # Mostrar solo columnas que tengan al menos un nulo para limpiar la vista
        return resumen_nulos[resumen_nulos['Casos Nulos'] > 0]

    elif modo == 'imputar_valor':
        for col in columnas_a_procesar:
            if df_copia[col].isnull().any():
                df_copia[col] = df_copia[col].fillna(valor_fijo)
        print(f"✔️ Nulos completados con el valor fijo: '{valor_fijo}' en las columnas seleccionadas.")
        return df_copia

    elif modo == 'imputar_metrica':
        for col in columnas_a_procesar:
            # La imputación por métricas solo tiene sentido en variables numéricas
            if np.issubdtype(df_copia[col].dtype, np.number):
                if df_copia[col].isnull().any():
                    if metrica == 'media':
                        valor_imputacion = df_copia[col].mean()
                    elif metrica == 'mediana':
                        valor_imputacion = df_copia[col].median()
                    else:
                        raise ValueError("La métrica debe ser 'media' o 'mediana'.")
                    
                    df_copia[col + '_imp'] = df_copia[col].fillna(valor_imputacion)
                    print(f"✔️ Columna '{col}': {df_copia[col].isnull().sum()} nulos imputados con la {metrica} ({valor_imputacion:.2f})")
            else:
                if df_copia[col].isnull().any():
                    print(f"⚠️ Advertencia: La columna '{col}' no es numérica. Se omitió la imputación por {metrica}.")
                    
        return df_copia
    else:
        raise ValueError("El modo debe ser 'identificar', 'imputar_valor' o 'imputar_metrica'.")
    
import pandas as pd
import pandas as pd

def normalizar_columnas(df):
    """
    Normaliza los nombres de las columnas de un DataFrame:
    1. Elimina columnas residuales de índices mal guardados (ej. 'unnamed:_0').
    2. Convierte todo a minúsculas.
    3. Elimina espacios en blanco al inicio y al final (strip).
    4. Reemplaza los espacios intermedios por guiones bajos (_).
    
    Parámetros:
    -----------
    df : pandas.DataFrame
        El DataFrame cuyas columnas se quieren limpiar y normalizar.
        
    Retorna:
    --------
    pandas.DataFrame
        Una copia del DataFrame con las columnas corregidas y filtradas.
    """
    # Hacer una copia para evitar modificar el DataFrame original por referencia
    df_copia = df.copy()
    
    # 1. Identificar y eliminar columnas tipo "unnamed" (frecuentes al leer CSVs con índices)
    columnas_unnamed = [col for col in df_copia.columns if 'unnamed' in str(col).lower()]
    if columnas_unnamed:
        df_copia = df_copia.drop(columns=columnas_unnamed)
        print(f"Se eliminaron las siguientes columnas residuales: {columnas_unnamed}")
    
    # 2. Aplicar las transformaciones de cadenas a las columnas restantes
    df_copia.columns = df_copia.columns.str.lower().str.strip().str.replace(' ', '_')
    
    print("Nombres de columnas normalizados correctamente.")
    return df_copia

import pandas as pd

def marcar_duplicados(df, nombre_columna='es_duplicado', columnas_especificas=None):
    """
    Detecta filas duplicadas en un DataFrame y añade una columna booleana.
    
    Parameters:
    -----------
    df : pandas.DataFrame
        El DataFrame a procesar.
    nombre_columna : str, por defecto 'es_duplicado'
        El nombre de la nueva columna que se creará.
    columnas_especificas : list, por defecto None
        Lista de columnas para evaluar la duplicidad. 
        Si es None, evalúa la fila completa.
        
    Returns:
    --------
    pandas.DataFrame
        Una copia del DataFrame con la nueva columna añadida.
    """
    # Creamos una copia para no modificar el DataFrame original por referencia
    df_resultado = df.copy()
    
    # '.duplicated(keep=False)' marca TODAS las ocurrencias del duplicado como True
    df_resultado[nombre_columna] = df_resultado.duplicated(subset=columnas_especificas, keep=False)
    
    return df_resultado

import pandas as pd
import re
import unicodedata

def limpiar_textos_dataframe(df, columnas=None):
    """
    Aplica una limpieza profunda a las columnas de tipo texto de un DataFrame:
    1. Elimina espacios al inicio y al final.
    2. Convierte todo el texto a minúsculas.
    3. Remueve tildes y caracteres diacríticos.
    4. Colapsa espacios múltiples en un solo espacio.
    
    Parámetros:
    -----------
    df : pandas.DataFrame
        El DataFrame que se quiere limpiar.
    columnas : list, opcional (por defecto None)
        Lista de columnas específicas a limpiar. Si es None, la función detecta 
        automáticamente todas las columnas de tipo objeto/string del DataFrame.
        
    Retorna:
    --------
    pandas.DataFrame
        Una copia del DataFrame con los textos normalizados.
    """
    # Hacer una copia para evitar modificar el DataFrame original por referencia
    df_copia = df.copy()
    
    # Definir la función auxiliar interna para procesar valores individuales
    def _limpiar_texto(x):
        if not isinstance(x, str):
            return x
        
        # 1. Limpiar espacios iniciales y finales
        x = x.strip()
        
        # 2. Pasar a minúsculas
        x = x.lower()
        
        # 3. Quitar tildes y acentos
        x = unicodedata.normalize('NFKD', x) \
                       .encode('ascii', 'ignore') \
                       .decode('utf-8')
        
        # 4. Eliminar espacios múltiples intermedios
        x = re.sub(r'\s+', ' ', x)
        
        return x

    # Si no se especifican columnas, buscamos automáticamente las de tipo texto ('object' o 'string')
    if columnas is None:
        columnas_a_procesar = df_copia.select_dtypes(include=['object', 'string']).columns.tolist()
    else:
        columnas_a_procesar = columnas

    # Aplicar la función de limpieza solo a las columnas seleccionadas
    for col in columnas_a_procesar:
        if col in df_copia.columns:
            # .map se aplica elemento a elemento en la serie (óptimo para strings)
            df_copia[col] = df_copia[col].map(_limpiar_texto)
            
    print(f"✔️ Limpieza de texto aplicada correctamente en las columnas: {columnas_a_procesar}")
    return df_copia

def renombrar_claves_por_año(dict_datos, prefijo='df_'):
    """
    Recibo un diccionario cuyas claves son strings largos que contienen
    un año de 4 dígitos (por ejemplo, nombres de ficheros originales).
    Devuelvo un diccionario nuevo donde las claves se sustituyen por
    un nombre corto y estandarizado, tipo 'df_2019', 'df_2021', etc.
    """
    dict_renombrado = {}

    for clave_original, dataframe in dict_datos.items():
        # Busco 4 dígitos seguidos dentro del nombre de la clave
        año_encontrado = re.findall(r'\d{4}', clave_original)

        # Construyo la nueva clave usando el primer año encontrado
        nueva_clave = f'{prefijo}{año_encontrado[0]}'

        # Guardo el DataFrame en el diccionario nuevo, con la clave corta
        dict_renombrado[nueva_clave] = dataframe

    return dict_renombrado

def transformar_df_a_formato_largo(df, columnas_fijas, columnas_a_desenrollar, nombre_var, nombre_valor):
    """
    Transformo un DataFrame de formato ancho a formato largo usando pd.melt().

    Parámetros:
    - df: DataFrame de entrada, en formato ancho
    - columnas_fijas: lista de columnas que se mantienen igual (id_vars)
    - columnas_a_desenrollar: lista de columnas que se convierten en filas (value_vars)
    - nombre_var: nombre de la columna nueva que contendrá los nombres de las columnas desenrolladas
    - nombre_valor: nombre de la columna nueva que contendrá los valores correspondientes

    Devuelvo el DataFrame ya transformado a formato largo.
    """
    df_largo = pd.melt(
        df,
        id_vars=columnas_fijas,
        value_vars=columnas_a_desenrollar,
        var_name=nombre_var,
        value_name=nombre_valor
    )

    return df_largo

def extraer_datos_evento(texto):
    """
    Recibo el texto de la columna 'Eventos', tipo '55 kg (06.04)'.
    Limpio caracteres invisibles (espacio de no separación, zero-width
    space) y referencias tipo '[n 2]' procedentes de Wikipedia.
    Separo la categoría de peso (antes del paréntesis) y la fecha
    (dentro del paréntesis). Devuelvo ambas en un diccionario.
    """
    # Sustituyo el espacio de no separación (\xa0) por un espacio normal
    texto_limpio = texto.replace('\xa0', ' ')

    # Elimino el carácter invisible zero-width space
    texto_limpio = texto_limpio.replace('\u200b', '')

    # Elimino referencias tipo [n 1], [n 2]... antes de extraer los datos
    texto_limpio = re.sub(r'\[.*?\]', '', texto_limpio)

    patron = re.search(r'(.+?)\s*\((.+?)\)', texto_limpio)

    if not patron:
        return {'Categoria': None, 'Fecha': None}

    categoria = patron.group(1).strip()
    fecha = patron.group(2).strip()

    return {'Categoria': categoria, 'Fecha': fecha}

def extraer_datos_atleta(texto, paises_conocidos):
    """
    Extraigo Nombre, Apellido, País, Resultados, Arrancada, Dos_tiempos
    y Total a partir del texto libre de la columna 'Atleta'.

    A diferencia de una división por posición fija, identifico el País
    comparando el final del texto con una lista de países conocidos.
    Esto permite manejar correctamente apellidos compuestos (ej. 'Van
    Bellinghen') y países compuestos (ej. 'Reino Unido').

    Devuelvo un diccionario con las 7 claves. Si el texto no encaja
    con el patrón esperado, devuelvo None en todos los campos.
    """
    # Limpio el caracter invisible (zero-width space) encontrado en los datos
    texto_limpio = texto.replace('\u200b', '')

    # Elimino referencias tipo [n 1], [n 2]... procedentes de Wikipedia
    texto_limpio = re.sub(r'\[.*?\]', '', texto_limpio)

    # Busco la parte numérica: Arrancada + Dos_tiempos = Total
    patron_numeros = re.search(r'(\d+)\s*\+\s*(\d+)\s*=\s*(\d+)', texto_limpio)

    if not patron_numeros:
        return {'Nombre': None, 'Apellido': None, 'País': None,
                'Resultados': None, 'Arrancada': None,
                'Dos_tiempos': None, 'Total': None}

    arrancada, dos_tiempos, total = patron_numeros.groups()
    resultados = patron_numeros.group(0)

    # La parte de texto es todo lo que hay ANTES de la parte numérica
    parte_texto = texto_limpio[:patron_numeros.start()].strip()
    palabras = parte_texto.split()

    # Busco, empezando por el final, la mayor cantidad de palabras finales
    # que coincidan con un país conocido (para manejar países de más de
    # una palabra, como 'Reino Unido')
    pais = None
    num_palabras_pais = 0

    for n in range(3, 0, -1):  # pruebo primero 3 palabras, luego 2, luego 1
        candidato = ' '.join(palabras[-n:])
        if candidato in paises_conocidos:
            pais = candidato
            num_palabras_pais = n
            break

    if pais is None:
        # Si no reconozco el país, uso la regla simple como respaldo
        pais = palabras[-1]
        num_palabras_pais = 1

    # El nombre es siempre la primera palabra
    nombre = palabras[0]

    # El apellido es todo lo que hay entre el nombre y el país,
    # sea una palabra o varias (permite apellidos compuestos)
    apellido = ' '.join(palabras[1:-num_palabras_pais])

    return {
        'Nombre': nombre,
        'Apellido': apellido,
        'País': pais,
        'Resultados': resultados,
        'Arrancada': arrancada,
        'Dos_tiempos': dos_tiempos,
        'Total': total
    }

def ordenar_categoria_peso(df, columna='Categoría'):
    """
    Ordeno los valores de una columna de categorías de peso (tipo '45 kg',
    '+109 kg') según su valor numérico real, en lugar del orden alfabético
    por defecto. Convierto la columna en category ordenada según ese criterio.
    """
    categorias_unicas = df[columna].unique()

    # Extraigo el valor numérico del peso y si la categoría lleva el signo '+',
    # para poder ordenar correctamente (ej. '+109 kg' va después de '109 kg')
    def clave_orden(categoria):
        peso = int(re.search(r'\d+', categoria).group())
        es_mas = categoria.strip().startswith('+')
        return (peso, es_mas)

    categorias_ordenadas = sorted(categorias_unicas, key=clave_orden)

    df[columna] = pd.Categorical(df[columna], categories=categorias_ordenadas, ordered=True)

    return df

def deteccion_outliers(df, variable_analisis):
    Q1 = df[variable_analisis].quantile(0.25)
    Q3 = df[variable_analisis].quantile(0.75)
    IQR = Q3 - Q1

    limite_inferior = Q1 - 1.5*IQR
    limite_superior = Q3 + 1.5*IQR

    print('Valor del segundo cuartil (25%): {:.2f}'.format(Q1))
    print('Valor del tercer cuartil (75%): {:.2f}'.format(Q3))
    print('Valor del rango intercuartil (IQR): {:.2f}'.format(IQR))

    print(f"Los valores atípicos se definen como aquellos que caen fuera del siguiente rango:")
    print(f"\t - Límite inferior (considerado extremadamente bajo): {limite_inferior:.2f}")
    print(f"\t - Límite superior (considerado extremadamente alto): {limite_superior:.2f}")

    condicion = (df[variable_analisis] < limite_inferior) | (df[variable_analisis]> limite_superior)

    return condicion

def extraer_tablas_scraping(dict_datos, year):
    """
    Recibo el diccionario de tablas obtenidas por web scraping para un año
    concreto. Identifico, entre todas las tablas de esa página, cuál es la
    de eventos masculinos y cuál la de eventos femeninos, mirando el primer
    valor de la primera columna (si empieza por '5' es masculino, ya que las
    categorías masculinas empiezan en 55 kg; si empieza por '4', es femenino).

    Devuelvo un DataFrame con las tablas masculina y femenina ya unidas,
    con las columnas renombradas a 'Eventos', 'Oro', 'Plata', 'Bronce', y
    con las columnas 'Año' y 'Genero' añadidas.
    """
    tablas_año = dict_datos[year]
    tabla_masculina = None
    tabla_femenina = None

    for tabla in tablas_año:
        # Solo me interesan las tablas con 4 columnas y que tengan 'Evento'
        # como nombre de la primera columna
        if tabla.shape[1] != 4 or 'Evento' not in tabla.columns[0]:
            continue

        primer_valor = str(tabla.iloc[0, 0])

        if primer_valor.startswith('5'):
            tabla_masculina = tabla.copy()
        elif primer_valor.startswith('4'):
            tabla_femenina = tabla.copy()

    resultados = []

    for tabla, genero in [(tabla_masculina, 'Masculino'), (tabla_femenina, 'Femenino')]:
        if tabla is not None:
            tabla.columns = ['Eventos', 'Oro', 'Plata', 'Bronce']
            tabla['Año'] = int(year)
            tabla['Genero'] = genero
            resultados.append(tabla)

    return pd.concat(resultados, ignore_index=True)