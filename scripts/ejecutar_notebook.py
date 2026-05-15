#!/usr/bin/env python3
"""
Script para ejecutar notebooks de Jupyter desde la terminal.
Uso: python ejecutar_notebook.py <path_al_notebook>
Ejemplo: python ejecutar_notebook.py TP1/PrimeraPractica.ipynb
"""

import sys
import subprocess
import os


def ejecutar_notebook(path_notebook):
    """
    Ejecuta un notebook de Jupyter usando nbconvert.

    Args:
        path_notebook (str): Ruta relativa al notebook .ipynb
    """
    if not os.path.exists(path_notebook):
        print(f"Error: El archivo {path_notebook} no existe.")
        return

    if not path_notebook.endswith(".ipynb"):
        print("Error: El archivo debe ser un .ipynb")
        return

    try:
        # Ejecutar el notebook usando nbconvert
        comando = [
            "python",
            "-m",
            "nbconvert",
            "--execute",
            "--to",
            "notebook",
            "--inplace",
            path_notebook,
        ]
        subprocess.run(comando, check=True)
        print(f"Notebook {path_notebook} ejecutado exitosamente.")
    except subprocess.CalledProcessError as e:
        print(f"Error al ejecutar el notebook: {e}")
    except FileNotFoundError:
        print("Error: jupyter no está instalado o no está en PATH.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: python ejecutar_notebook.py <path_al_notebook>")
        sys.exit(1)

    path = sys.argv[1]
    ejecutar_notebook(path)
