"""Template for API integration tests."""
import pytest
import requests
from typing import Dict, Any

class APITestBase:
    """Base class for API integration tests."""
    
    @pytest.fixture
    def api_base_url(self) -> str:
        """Get API base URL from environment."""
        import os
        return os.getenv("API_BASE_URL", "http://localhost:8000")
    
    @pytest.fixture
    def auth_headers(self) -> Dict[str, str]:
        """Get authentication headers."""
        import os
        api_key = os.getenv("API_KEY", "")
        return {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
    
    def make_request(
        self,
        method: str,
        url: str,
        headers: Dict[str, str],
        **kwargs
    ) -> requests.Response:
        """
        Make API request with proper error handling.
        
        Args:
            method: HTTP method (GET, POST, PUT, DELETE)
            url: Full URL
            headers: Request headers
            **kwargs: Additional arguments for requests
            
        Returns:
            Response object
        """
        try:
            response = requests.request(
                method=method,
                url=url,
                headers=headers,
                timeout=30,
                **kwargs
            )
            return response
        except requests.exceptions.Timeout:
            pytest.fail(f"Request timeout for {method} {url}")
        except requests.exceptions.ConnectionError:
            pytest.fail(f"Connection error for {method} {url}")
    
    def assert_status_code(self, response: requests.Response, expected: int):
        """Assert response status code with detailed error message."""
        if response.status_code != expected:
            error_msg = f"Expected status {expected}, got {response.status_code}"
            try:
                error_detail = response.json()
                error_msg += f"\nResponse: {error_detail}"
            except:
                error_msg += f"\nResponse: {response.text}"
            pytest.fail(error_msg)
    
    def assert_response_schema(self, data: Dict[str, Any], required_fields: list):
        """Assert response contains required fields."""
        missing = [field for field in required_fields if field not in data]
        if missing:
            pytest.fail(f"Missing required fields: {missing}")


@pytest.mark.api_integration
class TestExampleAPI(APITestBase):
    """Example API integration tests."""
    
    def test_health_check(self, api_base_url, auth_headers):
        """Test API health endpoint."""
        response = self.make_request(
            "GET",
            f"{api_base_url}/health",
            headers=auth_headers
        )
        self.assert_status_code(response, 200)
        data = response.json()
        assert data["status"] == "healthy"
    
    def test_create_resource(self, api_base_url, auth_headers):
        """Test resource creation."""
        payload = {
            "name": "Test Resource",
            "value": 123
        }
        
        response = self.make_request(
            "POST",
            f"{api_base_url}/resources",
            headers=auth_headers,
            json=payload
        )
        
        self.assert_status_code(response, 201)
        data = response.json()
        self.assert_response_schema(data, ["id", "name", "value", "created_at"])
        assert data["name"] == payload["name"]
        assert data["value"] == payload["value"]
    
    def test_get_resource(self, api_base_url, auth_headers):
        """Test resource retrieval."""
        # First create a resource
        create_response = self.make_request(
            "POST",
            f"{api_base_url}/resources",
            headers=auth_headers,
            json={"name": "Test", "value": 100}
        )
        resource_id = create_response.json()["id"]
        
        # Then retrieve it
        response = self.make_request(
            "GET",
            f"{api_base_url}/resources/{resource_id}",
            headers=auth_headers
        )
        
        self.assert_status_code(response, 200)
        data = response.json()
        assert data["id"] == resource_id
    
    def test_update_resource(self, api_base_url, auth_headers):
        """Test resource update."""
        # Create resource
        create_response = self.make_request(
            "POST",
            f"{api_base_url}/resources",
            headers=auth_headers,
            json={"name": "Original", "value": 100}
        )
        resource_id = create_response.json()["id"]
        
        # Update it
        update_payload = {"name": "Updated", "value": 200}
        response = self.make_request(
            "PUT",
            f"{api_base_url}/resources/{resource_id}",
            headers=auth_headers,
            json=update_payload
        )
        
        self.assert_status_code(response, 200)
        data = response.json()
        assert data["name"] == "Updated"
        assert data["value"] == 200
    
    def test_delete_resource(self, api_base_url, auth_headers):
        """Test resource deletion."""
        # Create resource
        create_response = self.make_request(
            "POST",
            f"{api_base_url}/resources",
            headers=auth_headers,
            json={"name": "To Delete", "value": 100}
        )
        resource_id = create_response.json()["id"]
        
        # Delete it
        response = self.make_request(
            "DELETE",
            f"{api_base_url}/resources/{resource_id}",
            headers=auth_headers
        )
        
        self.assert_status_code(response, 204)
        
        # Verify it's gone
        get_response = self.make_request(
            "GET",
            f"{api_base_url}/resources/{resource_id}",
            headers=auth_headers
        )
        self.assert_status_code(get_response, 404)
    
    def test_list_resources_with_pagination(self, api_base_url, auth_headers):
        """Test resource listing with pagination."""
        response = self.make_request(
            "GET",
            f"{api_base_url}/resources",
            headers=auth_headers,
            params={"skip": 0, "limit": 10}
        )
        
        self.assert_status_code(response, 200)
        data = response.json()
        self.assert_response_schema(data, ["items", "total", "skip", "limit"])
        assert isinstance(data["items"], list)
        assert len(data["items"]) <= 10
    
    def test_invalid_authentication(self, api_base_url):
        """Test that invalid auth is rejected."""
        invalid_headers = {"Authorization": "Bearer invalid_token"}
        
        response = self.make_request(
            "GET",
            f"{api_base_url}/resources",
            headers=invalid_headers
        )
        
        self.assert_status_code(response, 401)
    
    def test_validation_error(self, api_base_url, auth_headers):
        """Test validation error handling."""
        invalid_payload = {"value": "not_a_number"}  # Missing required 'name'
        
        response = self.make_request(
            "POST",
            f"{api_base_url}/resources",
            headers=auth_headers,
            json=invalid_payload
        )
        
        self.assert_status_code(response, 422)
        data = response.json()
        assert "detail" in data
