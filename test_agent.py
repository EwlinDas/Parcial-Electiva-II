import pytest
from tools import estimar_costo_lambda, recomendar_arquitectura, buscar_servicio_aws


# --- estimar_costo_lambda ---

def test_estimar_costo_lambda_returns_string():
    result = estimar_costo_lambda(invocaciones=1_000_000, duracion_ms=200, memoria_mb=128)
    assert isinstance(result, str)

def test_estimar_costo_lambda_contains_total():
    result = estimar_costo_lambda(invocaciones=5_000_000, duracion_ms=500, memoria_mb=512)
    assert "TOTAL ESTIMADO" in result

def test_estimar_costo_lambda_free_tier_zero_cost():
    # Within free tier: 1M invocations, short duration, minimal memory
    result = estimar_costo_lambda(invocaciones=1_000_000, duracion_ms=1, memoria_mb=128)
    assert "$0.0000 USD/mes" in result

def test_estimar_costo_lambda_above_free_tier():
    result = estimar_costo_lambda(invocaciones=10_000_000, duracion_ms=1000, memoria_mb=1024)
    assert "TOTAL ESTIMADO" in result
    # Cost should be non-zero
    assert "$0.0000" not in result

def test_estimar_costo_lambda_zero_invocations():
    result = estimar_costo_lambda(invocaciones=0, duracion_ms=200, memoria_mb=128)
    assert isinstance(result, str)
    assert "TOTAL ESTIMADO" in result


# --- recomendar_arquitectura ---

def test_recomendar_arquitectura_returns_string():
    result = recomendar_arquitectura(caso_de_uso="api_rest")
    assert isinstance(result, str)

@pytest.mark.parametrize("caso", ["api_rest", "streaming", "ml_inference", "static_web", "batch"])
def test_recomendar_arquitectura_valid_cases(caso):
    result = recomendar_arquitectura(caso_de_uso=caso)
    assert "Arquitectura recomendada" in result

def test_recomendar_arquitectura_invalid_case():
    result = recomendar_arquitectura(caso_de_uso="invalid_case")
    assert "no reconocido" in result
    assert "Opciones válidas" in result

def test_recomendar_arquitectura_case_insensitive():
    result = recomendar_arquitectura(caso_de_uso="API_REST")
    assert "Arquitectura recomendada" in result

def test_recomendar_arquitectura_empty_string():
    result = recomendar_arquitectura(caso_de_uso="")
    assert "no reconocido" in result


# --- buscar_servicio_aws ---

def test_buscar_servicio_aws_returns_string():
    result = buscar_servicio_aws(categoria="compute")
    assert isinstance(result, str)

@pytest.mark.parametrize("cat", ["compute", "storage", "database", "ai", "networking"])
def test_buscar_servicio_aws_valid_categories(cat):
    result = buscar_servicio_aws(categoria=cat)
    assert "Servicios AWS" in result

def test_buscar_servicio_aws_invalid_category():
    result = buscar_servicio_aws(categoria="quantum")
    assert "no reconocida" in result
    assert "Opciones válidas" in result

def test_buscar_servicio_aws_case_insensitive():
    result = buscar_servicio_aws(categoria="COMPUTE")
    assert "Servicios AWS" in result

def test_buscar_servicio_aws_empty_string():
    result = buscar_servicio_aws(categoria="")
    assert "no reconocida" in result
