# %%
#Importamos las librerias que vamos a usar durante el proyecto
import pandas as pd
import numpy as np

pd.set_option('display.max_columns',None)

# %%
#Importamos el 1 archivo CSV
df_artists = pd.read_csv(
    r'C:\Users\PROPIETARIO.000\OneDrive\Escritorio\Python\Ultimo proyecto\CLEANED_Spotify_artist_info.csv')
df_artists.sample(5)


# %%
#Importamos segundo archivo CSV sobre canciones
df_tracks= pd.read_csv(
    r'C:\Users\PROPIETARIO.000\OneDrive\Escritorio\Python\Ultimo proyecto\dataset.csv')
df_tracks.sample(5)

# %%
#Limpiar duplicados en canciones y extraer el artista principal, Pasa todo a minúsculas para que coincidan bien
#Quita los espacios de principio y finañ

df_tracks = df_tracks.drop_duplicates(subset=['track_id']).copy()

df_tracks['main_artist'] = (df_tracks['artists'].fillna('').astype(str) .str.split(';').str[0].str.strip().str.lower())


# %%

#Preparar la clave de unión en la tabla de artistas usando 'names'
df_artists['main_artist'] = (df_artists['names'].fillna('').astype(str).str.strip().str.lower())


# %%
# Eliminar artistas duplicados en df_artists para no multiplicar filas al unir
df_artists = df_artists.drop_duplicates(subset=['main_artist']).copy()

df_artists.sample(5)

# %%
#Unir ambos datasets (Left Join para conservar todas las canciones)
df_final = pd.merge(df_tracks,df_artists,on='main_artist',how='left',suffixes=('_track', '_artist'))
df_final.sample(5)

# %%

#Verificar resultados y requisitos mínimos (>50.000 filas y >20 columnas)
coincidencias = df_final['names'].notna().sum()
print(f"Filas finales: {df_final.shape[0]}")
print(f"Columnas finales: {df_final.shape[1]}")
print(f"Canciones que cruzaron con datos del artista: {coincidencias} ({coincidencias/len(df_final):.1%})")

# %%
df_final.info()

# %%
#Buscamos informacion de como se llaman las columnas para poder eliminar las que no necesitemos
df_final.columns

# %%
#Eliminar las 5 columnas innecesarias
columnas_borrar = ['Unnamed: 0', 'ids', 'names', 'genres']
df_final.drop(columns=[c for c in columnas_borrar if c in df_final.columns], inplace=True)

# %%
#Limpiar nulos críticos en canciones
df_final.dropna(subset=['track_name', 'artists'], inplace=True)

# %%
#Tratar nulos de las métricas del artista (cuando no hubo coincidencia en el cruce)
cols_artista_num = ['followers', 'monthly_listeners', 'num_releases', 'num_tracks', 'popularity_artist']
for col in cols_artista_num:
    df_final[col] = df_final[col].fillna(0)

# %%
#Transformar duración (ms -> minutos) y borrar duration_ms
df_final['duration_min'] = (df_final['duration_ms'] / 60000).round(2)
df_final.drop(columns=['duration_ms'], inplace=True)

# %%
# Filtrar outliers extremos de duración (ej. podcasts largos >30 min o cortes <0.5 min)
df_final = df_final[(df_final['duration_min'] >= 0.5) & (df_final['duration_min'] <= 30)].copy()

# %%
#CREACIÓN DE VARIABLES DE NEGOCIO (Feature Engineering)
# A) Colaboración vs Solista
df_final['tipo_artista'] = np.where(df_final['artists'].str.contains(';'), 'Colaboración', 'Solista')



# %%
# B) Nivel de popularidad de la canción
df_final['nivel_popularidad'] = pd.cut(
    df_final['popularity_track'],
    bins=[-1, 30, 60, 80, 100],
    labels=['Baja (0-30)', 'Media (31-60)', 'Alta (61-80)', 'Viral/Hit (>80)']
)


# %%

# C) Categoría de duración
df_final['categoria_duracion'] = pd.cut(
    df_final['duration_min'],
    bins=[0, 2.5, 4.0, 30],
    labels=['Corta (<2.5m)', 'Estándar (2.5-4m)', 'Larga (>4m)']
)


# %%
# D) Años de trayectoria del artista (usando first_release y last_release)
df_final['anio_inicio'] = pd.to_datetime(df_final['first_release'], errors='coerce').dt.year
df_final['anio_ultimo'] = pd.to_datetime(df_final['last_release'], errors='coerce').dt.year
df_final['trayectoria_anios'] = (df_final['anio_ultimo'] - df_final['anio_inicio']).fillna(0).clip(lower=0)



# %%
# E) Índice de eficiencia viral (Popularidad de la canción frente a seguidores del artista)
df_final['eficiencia_viral'] = (
    df_final['popularity_track'] / ((df_final['followers'] / 10000) + 1)
).round(2)



# %%
# Comprobación final de dimensiones
print(f"Dimensiones finales: {df_final.shape[0]} filas y {df_final.shape[1]} columnas.")

# %%
#Hacemos una mustra para visualizar como ha quedado el DataFrame

df_final.sample(10)

# %%
df_final.info()

# %%
pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)

# Tabla de auditoría completa: tipo de dato, nulos exactos y porcentaje
resumen_columnas = pd.DataFrame({
    'Tipo': df_final.dtypes,
    'No_Nulos': df_final.notna().sum(),
    'Nulos': df_final.isna().sum(),
    'Pct_Nulos': (df_final.isna().mean() * 100).round(2)
})

print(resumen_columnas)


# %%
#Eliminar columnas redundantes o técnicas
columnas_borrar = ['Unnamed: 0', 'ids', 'names', 'genres']
df_final.drop(columns=[c for c in columnas_borrar if c in df_final.columns], inplace=True)



# %%
#Eliminar la única fila con nulo en track_name / album_name / artists
df_final.dropna(subset=['track_name', 'album_name', 'artists'], inplace=True)


# %%
# Bandera de cruce para los 5.191 registros con datos externos del artista
# (Mantenemos los NaN en followers/oyentes para no distorsionar promedios con ceros falsos)
df_final['tiene_datos_artista'] = np.where(df_final['followers'].notna(), 'Con datos artista', 'Sin datos artista')



# %%
#Calcular trayectoria del artista (como first_release y last_release son float64 de años, restamos directo)
df_final['trayectoria_anios'] = np.where(
    df_final['first_release'].notna() & df_final['last_release'].notna(),
    (df_final['last_release'] - df_final['first_release']).clip(lower=0),
    np.nan
)



# %%
#Variables de negocio y etiquetas limpias para Power BI
df_final['tipo_artista'] = np.where(df_final['artists'].str.contains(';'), 'Colaboración', 'Solista')
df_final['explicit_label'] = np.where(df_final['explicit'], 'Explícita', 'Limpia')
df_final['es_hit'] = df_final['popularity_track'] >= 70
df_final['es_hit_label'] = np.where(df_final['es_hit'], 'Hit (>=70)', 'Estándar (<70)')

df_final['nivel_popularidad'] = pd.cut(
    df_final['popularity_track'],
    bins=[-1, 30, 60, 80, 100],
    labels=['Baja (0-30)', 'Media (31-60)', 'Alta (61-80)', 'Viral/Hit (>80)']
)

df_final['categoria_duracion'] = pd.cut(
    df_final['duration_min'],
    bins=[0, 2.5, 4, 30],
    labels=['Corta (<2.5m)', 'Estándar (2.5-4m)', 'Larga (>4m)']
)

df_final['eficiencia_viral'] = np.where(
    df_final['followers'].notna(),
    (df_final['popularity_track'] / ((df_final['followers'] / 10000) + 1)).round(2),
    np.nan
)



# %%

import os
# ==============================================================================
# 1. MATRIZ DE OPORTUNIDAD POR GÉNERO (Cuadrantes Estratégicos)
# ==============================================================================
df_generos = df_final.groupby('track_genre').agg(
    total_canciones=('track_id', 'count'),
    popularidad_media=('popularity_track', 'mean'),
    tasa_hits_pct=('es_hit', lambda x: (x.mean() * 100).round(2)),
    bailabilidad_media=('danceability', 'mean'),
    energia_media=('energy', 'mean')
).reset_index()

mediana_vol = df_generos['total_canciones'].median()
mediana_pop = df_generos['popularidad_media'].median()

def clasificar_genero(row):
    if row['popularidad_media'] >= mediana_pop and row['total_canciones'] < mediana_vol:
        return 'Nicho de Oro (Alta Pop / Baja Comp.)'
    elif row['popularidad_media'] >= mediana_pop and row['total_canciones'] >= mediana_vol:
        return 'Estrella (Alta Pop / Alta Comp.)'
    elif row['popularidad_media'] < mediana_pop and row['total_canciones'] >= mediana_vol:
        return 'Saturado (Baja Pop / Alta Comp.)'
    else:
        return 'Residual (Baja Pop / Baja Comp.)'

df_generos['cuadrante_estrategico'] = df_generos.apply(clasificar_genero, axis=1)

print("=== 1. TOP 10 NICHOS DE ORO (Oportunidades de mercado) ===")
print(df_generos[df_generos['cuadrante_estrategico'].str.contains('Nicho')]
      .sort_values(by='popularidad_media', ascending=False).head(10).to_string(index=False))




# %%
# ==============================================================================
# 2. EL "PUNTO DULCE" DE RITMO (BPM) Y DURACIÓN
# ==============================================================================
df_final['rango_tempo'] = pd.cut(
    df_final['tempo'],
    bins=[0, 90, 115, 135, 300],
    labels=['Lento (<90 BPM)', 'Moderado (90-115)', 'Bailable/Pop (115-135)', 'Rápido (>135 BPM)']
)

analisis_ritmo = (
    df_final.groupby(['rango_tempo', 'categoria_duracion'], observed=True)
    .agg(
        total_canciones=('track_id', 'count'),
        popularidad_media=('popularity_track', 'mean'),
        tasa_hits_pct=('es_hit', lambda x: (x.mean() * 100).round(2))
    )
    .reset_index()
    .sort_values(by='popularidad_media', ascending=False)
    .round(2)
)

print("\n=== 2. COMBINACIÓN ÓPTIMA DE RITMO (BPM) Y DURACIÓN ===")
print(analisis_ritmo.head(8).to_string(index=False))




# %%
# ==============================================================================
# 3. MAPA EMOCIONAL DE LA MÚSICA (Mood Musical: Energy vs. Valence)
# ==============================================================================
def clasificar_mood(row):
    if row['energy'] >= 0.5 and row['valence'] >= 0.5:
        return 'Euforia / Fiesta'
    elif row['energy'] >= 0.5 and row['valence'] < 0.5:
        return 'Intenso / Oscuro'
    elif row['energy'] < 0.5 and row['valence'] >= 0.5:
        return 'Calma / Positivo'
    else:
        return 'Melancólico / Triste'

df_final['mood_musical'] = df_final.apply(clasificar_mood, axis=1)

resumen_mood = (
    df_final.groupby('mood_musical')
    .agg(
        canciones=('track_id', 'count'),
        pct_catalogo=('track_id', lambda x: round(len(x) / len(df_final) * 100, 1)),
        popularidad_media=('popularity_track', 'mean'),
        tasa_hits_pct=('es_hit', lambda x: round(x.mean() * 100, 2))
    )
    .sort_values(by='popularidad_media', ascending=False)
    .round(2)
)

print("\n=== 3. RENDIMIENTO POR ESTADO DE ÁNIMO (MOOD) ===")
print(resumen_mood)



# %%
# ==============================================================================
# 4. FORMATO SONORO (Vocal vs. Instrumental / Acústico)
# ==============================================================================
df_final['formato_sonoro'] = np.select(
    [
        df_final['instrumentalness'] >= 0.5,
        df_final['acousticness'] >= 0.6
    ],
    [
        'Instrumental (>50%)',
        'Acústico / Orgánico'
    ],
    default='Vocal / Producción Moderna'
)

analisis_formato = (
    df_final.groupby('formato_sonoro')
    .agg(
        total_canciones=('track_id', 'count'),
        popularidad_media=('popularity_track', 'mean'),
        duracion_media=('duration_min', 'mean'),
        tasa_hits_pct=('es_hit', lambda x: (x.mean() * 100).round(2))
    )
    .sort_values(by='popularidad_media', ascending=False)
    .round(2)
)

print("\n=== 4. RENDIMIENTO POR FORMATO SONORO ===")
print(analisis_formato)



# %%

# ==============================================================================
# 5. DETECTOR DE "JOYAS OCULTAS" (Radar A&R sobre los 5.191 datos cruzados)
# ==============================================================================
df_cruzados = df_final[df_final['tiene_datos_artista'] == 'Con datos artista'].copy()

umbral_pop = df_cruzados['popularity_track'].quantile(0.90) # Top 10% más populares
umbral_fans = df_cruzados['followers'].quantile(0.25)       # 25% con menos seguidores

virales_organicos = (
    df_cruzados[
        (df_cruzados['popularity_track'] >= umbral_pop) & 
        (df_cruzados['followers'] <= umbral_fans)
    ]
    [['track_name', 'main_artist', 'track_genre', 'popularity_track', 'followers', 'eficiencia_viral']]
    .sort_values(by='eficiencia_viral', ascending=False)
)

print(f"\n=== 5. RADAR A&R: {len(virales_organicos)} CANCIONES VIRALES CON POCOS SEGUIDORES ===")
print(virales_organicos.head(10).to_string(index=False))




# %%
import os
os.makedirs('data/processed', exist_ok=True)
df_final.to_csv('data/processed/spotify_final_clean.csv', index=False, sep=';', decimal=',', encoding='utf-8-sig')
print("¡Guardado con éxito!")



