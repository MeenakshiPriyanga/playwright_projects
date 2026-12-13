# Create fixture "database"
#
# Setup:
# print "Database Connected"
#
# Give this data to test:
# {"user": "Priya", "balance": 1000}
#
# Test:
# verify user == Priya
# verify balance == 1000
#
# Teardown:
# print "Database Disconnected"

import pytest

@pytest.fixture
def database():
    print("Database Connected")
    userData = { "user" : "Priya", "balance" : 100 }
    yield userData
    print("Database Disconnected")
    
def test_db(database):
    assert database["user"] == "Priya"
    assert database["balance"] == 100  
    
    