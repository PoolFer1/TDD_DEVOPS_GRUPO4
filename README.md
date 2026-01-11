# Proyecto TDD/DevOps - API REST de Tareas

## Descripcion

Aplicacion CRUD de gestion de tareas desarrollada siguiendo **TDD (Test-Driven Development)** con integracion continua mediante **GitHub Actions**.

## Objetivos Cumplidos

- TDD: Ciclo RED, GREEN, REFACTOR implementado
- Pruebas Unitarias: 3+ tests funcionales con pytest
- CI/CD: Pipeline automatico con GitHub Actions
- Docker: Contenedorizacion de la aplicacion
- Cobertura: Reporte de cobertura de codigo
- Anti-patrones: Identificacion y documentacion

## Estructura del Proyecto

```
TDDDevops/
├── app.py                  # Aplicacion Flask (API REST)
├── pruebas/               # Carpeta de pruebas
│   ├── __init__.py       # Paquete Python
│   └── test_app.py       # Pruebas unitarias (pytest)
├── requirements.txt       # Dependencias Python
├── Dockerfile            # Configuracion Docker
├── .github/
│   └── workflows/
│       └── ci.yml        # Pipeline CI/CD
└── README.md            # Este archivo
```

## Instalacion y Uso

### Opción 1: Local

```bash
# 1. Instalar dependencias
pip install -r requirements.txt

# 2. Ejecutar tests
pytest pruebas/ -v

# 3. Ver cobertura
pytest pruebas/ --cov=app --cov-report=html

# 4. Ejecutar aplicación
python app.py
```

### Opción 2: Docker
on 2: Docker

```bash
# 1. Construir imagen
docker build -t tdd-devops-app .

# 2. Ejecutar contenedor
docker run -p 5000:5000 tdd-devops-app

# 3. Probar en navegador
# Abrir: http://localhost:5000
```

## Ciclo TDD Implementado

### Fase RED (Rojo)
- Tests escritos ANTES de la implementacion
- Tests fallan inicialmente (404 Not Found)
- Ejemplo: test_crear_tarea_red() falla porque /tareas no existe

### Fase GREEN (Verde)
- Implementacion minima para pasar tests
- Se crean los endpoints necesarios
- Tests pasan exitosamente

### Fase REFACTOR (Refactorizar)
- Mejora del codigo sin cambiar funcionalidad
- Extraccion de funcion buscar_tarea_por_id()
- Tests siguen pasando despues del refactor

##
### Tests Funcionales:
1. **test_home**: Verifica endpoint raíz
2. test_home: Verifica endpoint raiz
2. test_crear_tarea_red: Crear nueva tarea (POST)
3. test_obtener_tareas_red: Listar todas las tareas (GET)
4. test_obtener_tarea_por_id_red: Obtener tarea especifica (GET)

### Anti-patrones Identificados:
1. Test sin assertions: test_antipatron_sin_assertions()
   - No verifica nada, siempre pasa
   
2. Tests dependientes: test_antipatron_dependiente_parte1/2()
   - Dependen del orden de ejecucion

##
### GitHub Actions Workflow:
1. Checkout del codigo
2. Configuracion de Python 3.11
3. Instalacion de dependencias
4. Ejecucion de pruebas con pytest
5. Generacion de reporte de cobertura
6. Validacion exitosa

**Trigger**: Automatico en cada push o pull request a main

## Docker

### Caracteristicas:
- Imagen base: Python 3.11-slim
- Puerto expuesto: 5000
- Instalacion automatica de dependencias
- Ejecucion de aplicacion Flask

## Cobertura de Codigo

Ejecutar:
```bash
pytest pruebas/ --cov=app --cov-report=html
```

Ver reporte: htmlcov/index.html

## Tecnologias Utilizadas

- Lenguaje: Python 3.11
- Framework Web: Flask 3.0
- Testing: pytest 7.4
- Cobertura: pytest-cov 4.1
- CI/CD: GitHub Actions
- Contenedores: Docker

## Conceptos Aplicados

### TDD (Test-Driven Development)
Metodologia donde se escriben tests ANTES que el codigo de produccion.

Ventajas:
- Codigo mas confiable
- Menor cantidad de bugs
- Diseno mas limpio
- Documentacion viva

### DevOps
Integracion de desarrollo y operaciones para entregas mas rapidas y confiables.

Implementado:
- Integracion Continua (CI)
- Tests automaticos
- Pipeline automatizado

## Distribucion del Trabajo

| Rol | Responsabilidad |
|-----|-----------------|
| Investigación | Documentación TDD y estrategias |
| Diseño | Casos de prueba y criterios |
| Implementación | Pruebas unitarias con pytest |
| DevOps | Configuración pipeline CI/CD |
| Documentacion | Documentacion TDD y estrategias |
| Diseno | Casos de prueba y criterios |
| Implementacion | Pruebas unitarias con pytest |
| DevOps | Configuracion pipeline CI/CD |
| Documentacion | Anti-patrones y conclusiones |

## Entregables

- Codigo fuente con carpeta de pruebas (pruebas/)
- Archivo ci.yml (GitHub Actions)
- Dockerfile funcional
- Documentacion completa

##: Enero 2026

## 📄 Licencia
emico - ESPE
Materia: Programacion Avanzada (29359)
Fecha: Enero 2026

## Licencia

Proyecto educativo - Uso acade