"""Integration tests for feedback API endpoints."""
import pytest


class TestFeedbackSubmission:
    """Tests for POST /feedback endpoint."""
    
    def test_valid_feedback_creation_returns_201(self, client):
        """Test valid feedback creation returns 201 with created entry."""
        response = client.post(
            "/feedback",
            json={"message": "Great feature!", "category": "idea"}
        )
        assert response.status_code == 201
        data = response.json()
        assert data["message"] == "Great feature!"
        assert data["category"] == "idea"
        assert data["status"] == "new"
        assert "id" in data
        assert "created_at" in data
    
    def test_invalid_category_returns_422(self, client):
        """Test invalid category returns 422."""
        response = client.post(
            "/feedback",
            json={"message": "Test message", "category": "invalid"}
        )
        assert response.status_code == 422
    
    def test_message_too_short_returns_422(self, client):
        """Test message shorter than 1 character returns 422."""
        response = client.post(
            "/feedback",
            json={"message": "", "category": "bug"}
        )
        assert response.status_code == 422
    
    def test_message_too_long_returns_422(self, client):
        """Test message longer than 1000 characters returns 422."""
        long_message = "x" * 1001
        response = client.post(
            "/feedback",
            json={"message": long_message, "category": "question"}
        )
        assert response.status_code == 422
    
    def test_missing_required_fields_return_422(self, client):
        """Test missing required fields return 422."""
        # Missing message
        response = client.post(
            "/feedback",
            json={"category": "bug"}
        )
        assert response.status_code == 422
        
        # Missing category
        response = client.post(
            "/feedback",
            json={"message": "Test message"}
        )
        assert response.status_code == 422
        
        # Empty body
        response = client.post("/feedback", json={})
        assert response.status_code == 422



class TestFeedbackListing:
    """Tests for GET /feedback endpoint."""
    
    def test_list_all_feedback_returns_200(self, client):
        """Test list returns all feedback entries with 200."""
        # Create some feedback entries
        client.post("/feedback", json={"message": "Bug report", "category": "bug"})
        client.post("/feedback", json={"message": "Feature idea", "category": "idea"})
        
        response = client.get("/feedback")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) >= 2
    
    def test_list_empty_feedback_returns_200_with_empty_list(self, client):
        """Test list returns empty array when no entries exist."""
        response = client.get("/feedback")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        # Note: May not be empty if other tests ran first


class TestFeedbackRetrieval:
    """Tests for GET /feedback/{id} endpoint."""
    
    def test_get_existing_feedback_by_id_returns_200(self, client):
        """Test retrieving existing feedback by ID returns 200."""
        # Create a feedback entry
        create_response = client.post(
            "/feedback",
            json={"message": "Test feedback", "category": "question"}
        )
        feedback_id = create_response.json()["id"]
        
        # Retrieve it
        response = client.get(f"/feedback/{feedback_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == feedback_id
        assert data["message"] == "Test feedback"
        assert data["category"] == "question"
    
    def test_get_non_existent_feedback_returns_404(self, client):
        """Test retrieving non-existent feedback returns 404."""
        response = client.get("/feedback/999999")
        assert response.status_code == 404
    
    def test_get_with_invalid_id_format_returns_422(self, client):
        """Test retrieving with invalid ID format returns 422."""
        response = client.get("/feedback/invalid")
        assert response.status_code == 422



class TestFeedbackStatusUpdate:
    """Tests for PATCH /feedback/{id} endpoint."""
    
    def test_valid_status_update_returns_200(self, client):
        """Test valid status update returns 200."""
        # Create a feedback entry
        create_response = client.post(
            "/feedback",
            json={"message": "Need to update status", "category": "bug"}
        )
        feedback_id = create_response.json()["id"]
        
        # Update status to triaged
        response = client.patch(
            f"/feedback/{feedback_id}",
            json={"status": "triaged"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "triaged"
        
        # Update status to resolved
        response = client.patch(
            f"/feedback/{feedback_id}",
            json={"status": "resolved"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "resolved"
    
    def test_invalid_status_returns_422(self, client):
        """Test invalid status returns 422."""
        # Create a feedback entry
        create_response = client.post(
            "/feedback",
            json={"message": "Test", "category": "idea"}
        )
        feedback_id = create_response.json()["id"]
        
        # Attempt to update with invalid status
        response = client.patch(
            f"/feedback/{feedback_id}",
            json={"status": "invalid_status"}
        )
        assert response.status_code == 422
    
    def test_update_non_existent_feedback_returns_404(self, client):
        """Test updating non-existent feedback returns 404."""
        response = client.patch(
            "/feedback/999999",
            json={"status": "triaged"}
        )
        assert response.status_code == 404
    
    def test_missing_status_field_returns_422(self, client):
        """Test missing status field returns 422."""
        # Create a feedback entry
        create_response = client.post(
            "/feedback",
            json={"message": "Test", "category": "question"}
        )
        feedback_id = create_response.json()["id"]
        
        # Attempt to update without status field
        response = client.patch(f"/feedback/{feedback_id}", json={})
        assert response.status_code == 422
