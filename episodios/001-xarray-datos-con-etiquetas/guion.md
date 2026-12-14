---
id: 001-xarray
titulo: xarray: datos con etiquetas, como costales rotulados
tipo: episodio
etiquetas: xarray, datos, clima, finca
alias: xarray
---

# 001 — xarray: datos con etiquetas, como costales rotulados

**Concepto informático:** arreglos y datasets multidimensionales con etiquetas, alineación por coordenadas y zonas horarias en series temporales.

**Analogía de finca:** el cuaderno de campo de una finca cabe en hojas planas; el distrito completo — fincas, fechas, variables, lotes — necesita dimensiones nombradas. Cada dato lleva su rótulo, como un costal marcado: el sistema no mezcla enero con febrero ni Palmichal con Morro Azul, y si falta un costal, avisa en vez de inventarlo.

**Ejemplos:** lluvia diaria contra producción mensual alineadas por fecha; grilla satelital de verdor por latitud, longitud y fecha; promedio móvil de lluvia con días sin dato; serie mensual fechada a mitad de mes, como vienen los datos de cosecha.

**Caso real:** el PR #12037 a pydata/xarray, fusionado el 2026-12-13, corrigió que una fecha con zona horaria volviera corrida una hora y sin zona al leerla. En datos climáticos, una hora corrida puede cambiar el día de lluvia y con él todo el análisis. Filosofía: que el error grite y no se esconda.

Guion completo de narración en `guion-audio.txt`; audio en `audio.mp3`.
