MEMORIA DEL PROYECTO: SPOTIFY MUSIC ANALYTICS

Análisis de Factores de Éxito Comercial y Radar de Talento (A&R) mediante Python y Power BI

Autor: Nuria Esteban Palomino Herramientas utilizadas: Python (Pandas, NumPy, SciPy) y Microsoft Power BI Desktop

1. Descripción del Proyecto

Este proyecto de análisis de datos simula una consultoría estratégica dirigida al departamento de A&R (Artists and Repertoire) de una compañía discográfica. El objetivo principal es determinar qué características técnicas de una canción (ritmo, energía, bailabilidad, duración, positividad) y qué factores de trayectoria del artista influyen de forma decisiva en el éxito comercial dentro de la plataforma Spotify.

Para abordar el problema con rigor analítico, el proyecto abarca el ciclo completo del dato:

Extracción, Transformación y Carga (ETL en Python): Integración de dos fuentes de datos independientes, limpieza de valores duplicados y atípicos, gestión de valores nulos y creación de nuevas variables de negocio.

Análisis Estadístico e Inferencial: Aplicación de correlaciones no paramétricas, contrastes de hipótesis y segmentación estratégica de géneros musicales.

Visualización Ejecutiva (Power BI): Desarrollo de un cuadro de mando interactivo dividido en tres páginas con métricas dinámicas en DAX para facilitar la toma de decisiones sobre catálogo, perfil sonoro y captación de talento emergente.

2. Arquitectura de Datos y Organización de Archivos

El proyecto cumple con el requisito técnico de integrar al menos dos fuentes de datos distintas y superar las 50.000 filas y 20 columnas tras su unión:

Fuente 1 (dataset.csv): Catálogo original de Spotify con aproximadamente 114.000 canciones y 20 variables técnicas de audio, género y popularidad.

Fuente 2 (CLEANED_Spotify_artist_info.csv): Muestra externa con metadatos de audiencia y trayectoria de aproximadamente 15.000 artistas (seguidores, oyentes mensuales, número de lanzamientos y años de actividad).

Dataset Consolidado (spotify_final_clean.csv): Tras eliminar duplicados por identificador de pista (track_id), filtrar valores atípicos de duración y realizar una unión tipo Left Join mediante el nombre normalizado del artista principal, el conjunto de datos final cuenta con 89.692 filas y 35 columnas.

Estructura del Repositorio del Proyecto

Los archivos del proyecto se encuentran organizados de forma modular bajo la siguiente estructura de carpetas:

Carpeta data/:

data/raw/: Contiene los dos archivos CSV originales sin modificar (dataset.csv y CLEANED_Spotify_artist_info.csv).

data/processed/: Contiene los archivos limpios exportados desde Python que alimentan el cuadro de mando (spotify_final_clean.csv y generos_resumen.csv).

Carpeta src/:

etl_spotify.py: Script principal de Python que ejecuta todo el flujo de carga, limpieza, cruce de tablas, cálculos estadísticos y exportación.

Carpeta dashboard/:

spotify_analytics.pbix: Archivo del informe interactivo desarrollado en Power BI Desktop.

Archivos raíz:

README.md: Documentación técnica resumida del repositorio.

3. Requisitos Técnicos e Instalación

Programas Utilizados

Python (versión 3.10 o superior): Utilizado para el procesamiento masivo de datos, limpieza, unión de fuentes y pruebas estadísticas.

Visual Studio Code / Jupyter Notebook: Entorno de desarrollo empleado para programar y depurar el script de análisis.

Microsoft Power BI Desktop: Herramienta de inteligencia de negocio utilizada para el modelado de datos, creación de medidas DAX y diseño visual del dashboard.

Librerías de Python Empleadas

Pandas: Manipulación de estructuras de datos (DataFrames), deduplicación, cruce de tablas (merge) y agrupaciones.

NumPy: Operaciones matemáticas vectorizadas y generación condicional de nuevas columnas categóricas.

SciPy (scipy.stats): Ejecución de pruebas estadísticas de correlación de Spearman y contrastes de hipótesis no paramétricos (Mann-Whitney U y Kruskal-Wallis).

OS: Gestión automatizada de rutas y creación de carpetas de salida en el sistema operativo.

Instrucciones de Ejecución

Descargar la carpeta del proyecto en el equipo local.

Instalar las librerías necesarias ejecutando en la terminal el comando: pip install pandas numpy scipy.

Ejecutar el script principal ubicado en la carpeta de código: python src/etl_spotify.py.

Abrir el archivo dashboard/spotify_analytics.pbix con Power BI Desktop y pulsar el botón Actualizar para cargar los datos procesados.

4. Resultados y Conclusiones del Análisis

(Nota: Sustituye los valores entre corchetes [...] por las cifras exactas que aparecen en tus tarjetas y gráficos de Power BI antes de entregar el documento).

4.1. Visión General del Catálogo y Oportunidades por Género (Página 1)

Métricas Globales: El catálogo limpio comprende 89.692 canciones únicas, con una popularidad media global de 33.20 puntos sobre 100, una duración media de 3.28 minutos y una tasa de éxitos (Hits con popularidad igual o superior a 70) del 0.3

Géneros Líderes y Nichos de Oro: Los géneros musicales con mayor popularidad promedio son Anime, Chill y Emo. Mediante la segmentación estratégica, se identificaron géneros "Nicho de Oro" (como metal), los cuales combinan una alta aceptación comercial con una menor saturación de lanzamientos, representando las mejores oportunidades de inversión para una discográfica.

Distribución del Éxito: El 46.4% de las canciones del catálogo se sitúa en niveles bajos de popularidad (0-30), mientras que únicamente un 0.56%alcanza la categoría de éxito viral (>80), evidenciando una fuerte concentración del consumo en un porcentaje reducido de pistas.

4.2. El ADN Musical del Éxito (Página 2)

Impacto de la Duración: Las canciones con duración estándar (entre 2,5 y 4 minutos) concentran el mayor volumen del catálogo y alcanzan una popularidad media superior 34.4 frente a las pistas largas de más de 4 minutos 32.7, confirmando la penalización comercial de los temas excesivamente extensos en plataformas de streaming.

Colaboraciones frente a Solistas: Las canciones interpretadas en colaboración del total 22569, tienen menor cantidad de oyentes que los 67123 puntos de los temas en solitario. El test estadístico de Mann-Whitney U confirma que esta diferencia es estadísticamente significativa (p-valor < 0,05), validando las colaboraciones como palanca de crecimiento al sumar audiencias.

Perfil Emocional y Sonoro: Las canciones de mayor rendimiento comercial tienden a situarse en cuadrantes de alta energía (energy >= 0.5) y alta bailabilidad (danceability), predominando los tonos enérgicos y festivos frente a las composiciones puramente acústicas o melancólicas.

4.3. Radar de Talento y Peso de la Audiencia (Página 3)

Influencia de la Base de Seguidores: Sobre la submuestra de 5.191 canciones que cruzaron con metadatos externos de artistas, la mediana de oyentes mensuales es de 1.11mill. El análisis de correlación de Spearman demuestra que el tamaño previo de la audiencia del artista (followers y monthly_listeners) tiene una correlación mucho más fuerte con la popularidad final de la canción que las variables acústicas aisladas.

Detección de Joyas Ocultas (Radar A&R): Gracias al índice de Eficiencia Viral creado en Python, se identificaron canciones con un rendimiento anómalo positivo —como experience hecha en colaboración—, que logran superar los 75 puntos de popularidad contando con una base reducida de seguidores. Estos perfiles constituyen objetivos prioritarios de captación para equipos de A&R antes de que sean fichados por grandes sellos.

5. Próximos Pasos

Para dar continuidad y ampliar el alcance de este informe en futuras fases, se proponen las siguientes mejoras:

Enriquecimiento completo mediante API: Conectar Python con la API oficial de Spotify (Spotipy) para extraer los metadatos de audiencia del porcentaje restante de artistas que no figuraban en la muestra externa.

Análisis de Estacionalidad Temporal: Incorporar la fecha exacta de lanzamiento de cada pista para estudiar patrones estacionales (lanzamientos de verano frente a invierno) y la evolución histórica de la duración media de las canciones.

Modelado Predictivo (Machine Learning): Implementar algoritmos de clasificación supervisada (como Random Forest o XGBoost) para estimar la probabilidad de éxito de una canción antes de su publicación.

Automatización en la Nube: Desplegar el script de Python en un entorno automatizado y conectarlo a Power BI Service para programar actualizaciones periódicas sin intervención manual.

6. Contribuciones y Autoría

Autor principal: Nuria Esteban Palomino— Diseño de la arquitectura ETL, programación en Python, análisis estadístico, modelado DAX y diseño del dashboard en Power BI.

Fuentes de datos: Datasets públicos proporcionados por la comunidad de Kaggle (Spotify Tracks Dataset y Spotify Artist Metadata).

Contribuciones: Proyecto abierto a revisiones, sugerencias de nuevas métricas o mejoras visuales en el cuadro de mando mediante solicitudes de cambio (Pull Requests) en el repositorio asociado.
