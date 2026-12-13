import pytest
from pydantic import ValidationError
from models.SearchTransactionRequest import SearchTransactionRequest

# 1. Test Case for Valid Data
def test_valid_payload():
    valid_payload = {
        "transaction_id": "9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d",
        "environment": "prod",
        "case_id": "CASE-2026-XYZ",
        "include_history": True
    }
    
    # Instantiate the model
    request_obj = SearchTransactionRequest(**valid_payload)
    
    # Assert fields parsed properly
    assert request_obj.environment == "prod"
    assert request_obj.case_id == "CASE-2026-XYZ"
    assert request_obj.include_history is True


# 2. Test Case for Invalid Data
def test_invalid_payload():
    invalid_payload = {
        "transaction_id": "not-a-valid-uuid",
        "environment": "invalid_env",
        "case_id": "12345",
        "include_history": "not-a-boolean"
    }
    
    # Expect a ValidationError to be raised
    with pytest.raises(ValidationError) as exc_info:
        SearchTransactionRequest(**invalid_payload)
        
    # Optional: Verify that specific errors are present in the exception
    errors = exc_info.value.errors()
    error_fields = [err["loc"][0] for err in errors]
    
    assert "transaction_id" in error_fields
    assert "environment" in error_fields
