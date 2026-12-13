
🎯 Mini Project (Do This Before Phase 7)

Create this project:

pytest_demo/
│
├── conftest.py
│
├── pytest.ini
│
└── tests/
      ├── test_math.py
      └── test_login.py
In conftest.py

Create fixtures:

student
database

In pytest.ini

Register:

smoke
regression

In test_math.py
Use the student fixture.
Create 2 tests.

In test_login.py
Use @pytest.mark.parametrize() with 3 users.
Mark the test as @pytest.mark.smoke.

This small exercise will make all the concepts stick.