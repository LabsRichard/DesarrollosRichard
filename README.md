# Data Analytics - Entorno de Trabajo

Este es el espacio de trabajo para los Trabajos Prácticos y herramientas de análisis de datos.

## Estructura
- **notebooks**: Todos los notebooks de Jupyter (.ipynb) para ejercicios y prácticas.
- **scripts**: Scripts ejecutables, como herramientas para ejecutar notebooks.
- **src**: Código fuente Python reutilizable y módulos.
- **data**: Datos del proyecto.
  - **raw**: Datos de entrada sin procesar.
  - **pre_entrega**: Sets de datos específicos para la pre-entrega del proyecto.
- **docs**: Documentación y procedimientos.
- **tests**: Pruebas unitarias.

## Ejecutar Notebooks desde Terminal

Para ejecutar notebooks localmente desde la terminal:

1. Asegúrate de tener Jupyter instalado: `pip install notebook`
2. Ejecuta un notebook específico:
   ```bash
   python scripts/ejecutar_notebook.py notebooks/PrimeraPractica.ipynb
   ```
3. El script ejecutará el notebook y guardará los resultados en el mismo archivo.

Nota: Los notebooks están diseñados para Colab, pero pueden ejecutarse localmente.
