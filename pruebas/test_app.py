"""
Pruebas unitarias para la API de Tareas
Desarrollado con TDD (Test-Driven Development)
"""

import pytest
import sys
import os

# Agregar el directorio padre al path para importar app
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import app, tareas
import app as app_module


@pytest.fixture
def client():
    """Fixture para crear un cliente de prueba"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


@pytest.fixture(autouse=True)
def limpiar_tareas():
    """Limpia las tareas y reinicia el contador antes de cada test"""
    tareas.clear()
    app_module.siguiente_id = 1
    yield


def test_home(client):
    """Test básico: verificar que la API responde"""
    response = client.get('/')
    assert response.status_code == 200
    assert b'API de Tareas' in response.data


# ============================================
# CICLO TDD #1: CREAR TAREA
# ============================================

def test_crear_tarea_red(client):
    """
    RED: Este test DEBE FALLAR inicialmente
    Captura: Muestra que el endpoint no existe (404)
    """
    nueva_tarea = {
        "titulo": "Comprar pan",
        "descripcion": "Ir a la panadería"
    }
    response = client.post('/tareas', json=nueva_tarea)
    
    # Este test fallará porque el endpoint no existe aún
    assert response.status_code == 201
    data = response.get_json()
    assert data['titulo'] == "Comprar pan"
    assert 'id' in data


# ============================================
# CICLO TDD #2: OBTENER TODAS LAS TAREAS
# ============================================

def test_obtener_tareas_red(client):
    """
    RED: Este test DEBE FALLAR inicialmente
    Captura: Muestra que el endpoint no existe (404)
    """
    response = client.get('/tareas')
    
    # Este test fallará porque el endpoint no existe aún
    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data, list)
    assert len(data) == 0


# ============================================
# CICLO TDD #3: OBTENER TAREA POR ID
# ============================================

def test_obtener_tarea_por_id_red(client):
    """
    RED: Este test DEBE FALLAR inicialmente
    """
    # Primero creamos una tarea
    nueva_tarea = {"titulo": "Estudiar", "descripcion": "Estudiar TDD"}
    client.post('/tareas', json=nueva_tarea)
    
    # Intentamos obtener la tarea
    response = client.get('/tareas/1')
    
    assert response.status_code == 200
    data = response.get_json()
    assert data['id'] == 1
    assert data['titulo'] == "Estudiar"


# ============================================
# ANTI-PATRON #1: Test sin assertions
# ============================================

def test_antipatron_sin_assertions(client):
    """
    ANTI-PATRON: Test que no verifica nada
    Este test siempre pasara, no es util
    """
    response = client.get('/')
    # No hay assertions, el test no verifica nada


# ============================================
# ANTI-PATRON #2: Test dependiente
# ============================================

def test_antipatron_dependiente_parte1(client):
    """
    ANTI-PATRON: Test que depende de otro test
    Esto hace que los tests no sean independientes
    """
    nueva_tarea = {"titulo": "Tarea compartida", "descripcion": "Prueba"}
    response = client.post('/tareas', json=nueva_tarea)
    # Este test deja datos que otros tests podrian usar (MAL)


def test_antipatron_dependiente_parte2(client):
    """
    Este test podria fallar si se ejecuta solo
    porque espera datos del test anterior
    """
    # Asume que ya hay tareas creadas por otro test
    response = client.get('/tareas')
    # Podria fallar si se ejecuta de forma independiente
