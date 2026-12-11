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
```text
.
├── data/
│   ├── raw/          # archivos originales descargados (no se suben a GitHub)
│   └── processed/    # datos ya limpios y convertidos (no se suben a GitHub)
├── notebooks/        # análisis, numerados por orden de ejecución
├── src/              # código reutilizable
├── reports/
│   └── figures/      # gráficos finales
├── tests/            # comprobaciones automáticas
├── .gitignore        # qué archivos ignora Git
└── README.md
```
## 5. Cómo reproducirlo
[Se completa al tener el flujo: entorno, descarga de datos, orden de ejecución.]

## 6. Decisiones de método
- Los incidentes sin tiempo de llegada se excluyen del modelo, sin rellenarlos, y se informa cuántos son.
- Las coordenadas no se rellenan: se usan las redondeadas a 50 m, que siempre están presentes. Las exactas están ocultas en viviendas por privacidad.
- El texto "NULL" de los archivos se convierte en valor vacío.
- Solo se usan variables conocidas en el momento del aviso.
- Las columnas con muchos vacíos se evalúan una a una antes de descartarlas.
- Incidentes y movilizaciones se unen por número de incidente y año.

## 7. Diario de avance
- [x] 2026-12-10: repositorio y estructura de carpetas creados
- [x] 2026-12-10: seis archivos oficiales descargados y revisados (columnas y metadata)
- [x] 2026-12-11: entorno de Python y VS Code conectados a Ubuntu
- [x] 2026-12-11: README base creado
- [x] 2026-12-11: preguntas y periodo (2015–2025) definidos
- [x] 2026-12-11: primer commit y requirements.txt
- [ ] Limpieza de datos
- [ ] Análisis exploratorio
- [ ] Modelo base
- [ ] Conclusiones

## 8. Trabajo futuro
Ideas fuera del alcance de esta versión, que podrían añadirse más adelante:
- Actualización anual: incorporar cada año nuevo cerrado (2026 en adelante) con un proceso automatizado, y comparar los resultados entre años.
- Variables de contexto: clima, tráfico y distancia por calles, cada una con la licencia de su fuente.

## 9. Autor
Eduardo Sánchez-Durán