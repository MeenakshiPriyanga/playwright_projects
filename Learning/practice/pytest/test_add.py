from calculator import add
import pytest

#without pytest
def get_numbers():
    return [1,2,3]


def test_add():
    assert add(2,3) == 5
    
def test_add():
    numbers = get_numbers() 
    assert sum(numbers) == 6    
    
#pytest --> use fixtures    
@pytest.fixture #Special Helper
def get_num():
    print("Creating numbers")
    return [1,2,3]  

def test_sum(get_num):
    print("Inside Test")
    assert sum(get_num)==6  
    
# Pytest
# ↓
# Saw test needs "numbers"
# ↓
# Looked for fixture
# named "numbers"
# ↓
# Ran it
# ↓
# Passed result to test  

# Default fixture creates fresh data for every test.

# Exactly like Playwright creates fresh page for every test.

  
 #yield
 
@pytest.fixture
def student():

    # SETUP
    print("CREATE STUDENT")

    student_data = {
        "name": "Priya"
    }

    yield student_data

    # TEARDOWN
    print("DELETE STUDENT") 
    
def test_name(student):
    print("RUN TEST")

    assert student["name"] == "Priya"    
    
# return = GIVE AND LEAVE
# yield = GIVE AND COME BACK    

# return vs yield
# return
# Create
#    ↓
# return object
#    ↓
# Fixture finished ❌

# yield
# Create
#    ↓
# yield object
#    ↓
# Test runs
#    ↓
# Come back
#    ↓
# Cleanup


########################

# Everything above yield: # SETUP

# Everything below yield: # TEARDOWN

# FIXTURE
# │
# ├── SETUP
# │
# │   Create resource
# │
# ├── YIELD
# │
# │   Give resource to test
# │
# ├──── TEST RUNS ────
# │
# └── TEARDOWN
#     Delete / Close resource

@pytest.fixture
def transaction():
    print("CREATE TRANSACTION")

    transaction_data = {
        "id": 1001,
        "amount": 5000
    }

    yield transaction_data

    print("DELETE TRANSACTION")
    
def test_transaction_amount(transaction):
    assert transaction["amount"] == 5000    
    
# CREATE STUDENT
#       ↓
# TEST
#       ↓
# FAIL ❌
#       ↓
# TEARDOWN STILL RUNS
#       ↓
# DELETE STUDENT    

###################################

# Imagine:

# Browser opened
#       ↓
# Test failed
#       ↓
# Browser should still close



from playwright.sync_api import sync_playwright


@pytest.fixture
def page():

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=False
        )

        page = browser.new_page()

        yield page

        browser.close()
        
# @pytest.fixture
# def page()
#        │
#        ▼
# Start Playwright
#        │
#        ▼
# Launch Chromium
#        │
#        ▼
# Create Page
#        │
#        ▼
#    yield page
#        │
#        │
#        ├──────────────► def test_google(page)
#        │                       │
#        │                       ▼
#        │                 page.goto(...)
#        │                       │
#        │                       ▼
#        │                  Test Finished
#        │
#        ◄───────────────────────┘
#        │
#        ▼
# browser.close()        