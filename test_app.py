from fastapi.testclient import TestClient
from app.main import app
import os
from unittest.mock import patch, MagicMock

# Create a TestClient
client = TestClient(app)

def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert "AutoSage" in response.text
    assert "Vehicle Info" in response.text

@patch('app.routes.get_vehicle_info')
def test_get_info(mock_get_info):
    # Mock the Gemini response
    mock_get_info.return_value = "## Tesla Model 3 Review\\n\\nIt is a great electric car."
    
    response = client.post("/info", data={"vehicle_name": "Tesla Model 3"})
    assert response.status_code == 200
    assert "Tesla Model 3" in response.text
    assert "Analysis Result" in response.text

@patch('app.routes.compare_vehicles')
def test_compare_vehicles(mock_compare):
    mock_compare.return_value = "## Comparison\\n\\nVehicle A is faster."
    
    response = client.post("/compare", data={"vehicle1": "Tesla", "vehicle2": "Ford"})
    assert response.status_code == 200
    assert "Vs Comparison" in response.text

@patch('app.routes.get_maintenance_tips')
def test_maintenance_tips(mock_dev):
    mock_dev.return_value = "## Maintenance Tips\\n\\nCheck tires."
    
    response = client.post("/maintenance", data={"vehicle_type": "SUV"})
    assert response.status_code == 200
    assert "Maintenance" in response.text
