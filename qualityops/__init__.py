"""QualityOps AI: motor de métricas de calidad para proyectos Python con Git.

Regla de diseño (D13): ninguna función asume que analiza este repositorio;
todas reciben la ruta del proyecto a analizar.
"""

# Debe coincidir con la última versión publicada en CHANGELOG.md (defecto 9: se quedó en 0.1.0
# desde el inicio y la API reportaba una versión falsa; lo vigila test_version_coincide_con_changelog).
__version__ = "1.1.0"
