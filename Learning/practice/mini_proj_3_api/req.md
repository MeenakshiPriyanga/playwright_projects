Build these 5 exercises:

Create an api_context fixture with playwright.request.new_context(), yield, and dispose(). Write a GET test that verifies status and JSON data.
Create a POST request from JSON test data and use @pytest.mark.parametrize() to run three datasets.
Create a small UsersApi or TransactionsApi client with create, get, update, and delete methods. Your test must not contain raw endpoint interaction everywhere.
Create test data through an API fixture:
SETUP
 ↓
POST resource
 ↓
yield resource
 ↓
TEST
 ↓
DELETE resource

Intentionally fail the test once and confirm cleanup still executes.

Build one hybrid test:

API
 ↓
Create State

UI
 ↓
Open / Search / Verify

API
 ↓
Cleanup