# app-gfs
App interactiva en Streamlit para explorar las condiciones iniciales del modelo GFS interpoladas a la malla FV3: temperatura, humedad específica y ozono sobre un recorte del dominio.
_Proyecto desarrollado como parte de un curso de la Licenciatura en Ciencias de la Tierra (UNAM)._

**Demo**: https://borrador-app-gfs-rxzn4dppnwtv2p9j5lqkrd.streamlit.app/

### Qué hace
- Mapa: campo de la variable elegida en cualquier nivel del modelo (1 a 64), con mínimo, promedio, máximo e histograma de la distribución.
- Perfil vertical: perfil en altura (km) para una ciudad, con opción de compararla con otra (CDMX, Querétaro, Monterrey, Mérida, Acapulco, Miami, Houston).
- Conversión de unidades: temperatura en °C, humedad en g/kg y ozono en ppb (aproximado).

### Datos
gfs_recorte.nc: recorte de condiciones iniciales del GFS en la malla FV3 (coordenadas geolat y geolon, 64 capas verticales, altura a partir de zh).

### Cómo correrla
git clone <https://github.com/itzelramgo83-dev/app-gfs.git>
cd app-gfs
pip install -r requirements.txt
streamlit run app.py
​
### Pruebas
pip install pytest
pytest

Las funciones de cálculo (conversión de unidades, punto de malla más cercano, altura de capas) están en gfs_utils.py y se prueban en tests/.

### Herramientas
Python · xarray · NumPy · Matplotlib · Streamlit · netCDF4

### Posibles mejoras
- Agregar más variables del modelo (viento, presión).
- Cortes verticales entre dos puntos.
- Comparar distintas fechas de inicialización.
