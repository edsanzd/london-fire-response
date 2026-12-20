# Tiempos de respuesta del London Fire Brigade: análisis y predicción de la llegada del primer camión

*Del aviso a la llegada: salida de la estación, trayecto y retrasos (datos abiertos del LFB)*

> Estado: en construcción. Este README se actualiza en cada paso del proyecto.

## 1. Problema
Cada segundo cuenta en una emergencia, y un solo segundo puede marcar la diferencia a la hora de salvar una vida.

Este proyecto analiza qué factores influyen en el tiempo que tarda el primer camión del London Fire Brigade en llegar a un incidente, y mide si ese tiempo se puede predecir con la información disponible en el momento del aviso. Separar la demora entre la salida de la estación y el trayecto por la calle permite ver dónde hay margen de mejora logística.

## 2. Preguntas del proyecto
1. **Evolución:** ¿cómo ha cambiado el tiempo de llegada del primer camión entre 2015 y 2025, y qué efecto tuvo el periodo del COVID?
2. **Dónde y cuándo:** ¿en qué distritos, días y horas se tarda más en llegar?
3. **Salida frente a trayecto:** del tiempo total, ¿qué parte corresponde a la salida de la estación y qué parte al trayecto por la calle?
4. **Predicción:** ¿se puede predecir el tiempo de llegada con la información disponible en el momento del aviso, y mejora el resultado a una línea base simple?

## 3. Datos y licencia
**Fuente:** London Datastore, London Fire Brigade.
- [Incident records](https://data.london.gov.uk/dataset/london-fire-brigade-incident-records)
- [Mobilisation records](https://data.london.gov.uk/dataset/london-fire-brigade-mobilisation-records)

**Periodo:** del 1 de enero de 2015 al 31 de diciembre de 2025. Los archivos descargados incluyen datos hasta octubre de 2026, pero se descartan al procesarlos para trabajar solo con años completos.

**Datos originales:** no se incluyen en este repositorio. Se descargan desde la fuente oficial.

**Licencia de los datos:** [Open Government Licence v2.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/2/).
Contains public sector information licensed under the Open Government Licence v2.0.

Este proyecto es independiente y no tiene relación oficial con LFB.

## 4. Estructura del repositorio
.
├── data/
│   ├── raw/            # archivos originales descargados (no se suben a GitHub)
│   └── processed/      # copias Parquet de los originales y datos limpios (no se suben a GitHub)
├── notebooks/          # análisis, numerados por orden de ejecución
├── src/
│   └── lfb/            # paquete del proyecto: funciones reutilizables
├── reports/
│   └── figures/        # gráficos finales
├── tests/              # comprobaciones automáticas
├── .gitignore          # qué archivos ignora Git
├── pyproject.toml      # define el paquete lfb para instalarlo con pip
├── README.md
└── requirements.txt    # versiones fijas de las librerías

## 5. Cómo reproducirlo (borrador)
1. Clonar el repositorio y entrar en la carpeta.
2. Crear y activar el entorno virtual (Python 3.10):
   `python3 -m venv .venv` y `source .venv/bin/activate`
3. Instalar las dependencias: `pip install -r requirements.txt`
4. Instalar el paquete del proyecto en modo editable: `pip install -e .`
5. Descargar del London Datastore los 6 archivos originales (3 de incidentes y 3 de movilizaciones) y guardarlos sin cambiar el nombre en `data/raw/`.
6. Ejecutar los notebooks en orden: `lfb_01_data_audit`, `lfb_02_cleaning`…
   La primera ejecución de `lfb_01` convierte los archivos originales a Parquet en `data/processed/` (entre 30 y 60 minutos; los Excel son lentos de leer). Las siguientes ejecuciones tardan pocos minutos.
7. Memoria: el proyecto se ha probado con 3,7 GB de RAM; los datos se leen por columnas o por bloques para no superar ese límite.

## 6. Decisiones de método
- Los incidentes sin tiempo de llegada se excluyen del modelo, sin rellenarlos, y se informa cuántos son.
- Las coordenadas no se rellenan: se usan las redondeadas a 50 m, que siempre están presentes. Según la metadata del LFB, las exactas están ocultas en viviendas por privacidad
- El texto "NULL" de los archivos se convierte en valor vacío.
- Solo se usan variables conocidas en el momento del aviso.
- Las columnas con muchos vacíos se evalúan una a una antes de descartarlas.
- Incidentes y movilizaciones se unen por número de incidente (sin el sufijo ".00" de los archivos antiguos) y año.

## 7. Diario de avance
- [x] 2026-12-10: repositorio y estructura de carpetas creados
- [x] 2026-12-10: seis archivos oficiales descargados y revisados (columnas y metadata)
- [x] 2026-12-11: entorno de Python y VS Code conectados a Ubuntu
- [x] 2026-12-11: README base creado
- [x] 2026-12-11: preguntas y periodo (2015–2025) definidos
- [x] 2026-12-11: primer commit y requirements.txt
- [x] 2026-12-19: auditoría de datos (notebook `lfb_01`) y conversión de los originales a Parquet
- [x] 2026-12-19: paquete `lfb` con funciones compartidas
- [x] 2026-12-19: limpieza de datos (notebook `lfb_02`), tablas limpias de incidentes y movilizaciones
- [x] 2026-12-19: análisis exploratorio (notebook `lfb_03`) y 4 figuras en `reports/figures/`
- [x] 2026-12-20: modelado (notebook `lfb_04`): referencias, Ridge, Random Forest y gradient boosting con   validación temporal, e interpretación con SHAP
- [x] 2026-12-20: tests con `pytest`, CI con GitHub Actions y repositorio privado en GitHub
- [x] Limpieza de datos
- [x] Análisis exploratorio
- [x] Modelo base
- [x] Tests y CI
- [ ] Conclusiones

## 8. Trabajo futuro
Ideas fuera del alcance de esta versión, que podrían añadirse más adelante:
- Actualización anual: incorporar cada año nuevo cerrado (2026 en adelante) con un proceso automatizado, y comparar los resultados entre años.
- Variables de contexto: clima, tráfico y distancia por calles, cada una con la licencia de su fuente.

## 9. Autor
Eduardo Sánchez-Durán