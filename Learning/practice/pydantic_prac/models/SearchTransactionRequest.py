from pydantic import BaseModel, Field, ValidationError, field_validator
from uuid import UUID
from typing import Optional
from enum import Enum

class Env(str, Enum):
    PRODUCTION = "prod"
    QA = "qa"
    DEV = "dev"
    UAT = "uat"


class SearchTransactionRequest(BaseModel):
    """Model representing a transaction search request query."""
    transaction_id : UUID = Field(description = "Unique Indentifier of the transaction")
    # environment : str = Field(min_length = 1, description ="The target deployment environment", examples = ["dev","qa","uat","prod"])
    environment : Env = Field(min_length = 1, description ="The target deployment environment", examples = ["dev","qa","uat","prod"])    
    case_id : Optional["str"] = Field(default=None, description = "Optional case management system identifier associated with the transaction.")
    include_history : Optional[bool] = Field(default=False, description ="Flag indicating whether to retrieve historical modification logs.")

# 3. Custom Field Validator
@field_validator("case_id")
@classmethod
def validate_case_id_format(cls, value: Optional[str]) -> Optional[str]:
    """Custom validator to ensure case_id follows a specific prefix pattern if provided."""
    if value is not None:
        # Strip whitespace
        value = value.strip()
        # Custom logic: case_id must start with 'CASE-'
        if not value.upper().startswith("CASE-"):
            raise ValueError("case_id must start with 'CASE-' prefix")
    return value    

# @field_validator("environment")
# @classmethod
# def validate_env(cls, value: Optional[str]) -> Optional[str]:
#     """Custom Validator to ensure env is proper text"""
#     if value is not None:
#         env = ["dev", "qa", "uat","prod"]
#         if value not in env:
#             raise ValueError("Invalid Env!!")
#     return value    