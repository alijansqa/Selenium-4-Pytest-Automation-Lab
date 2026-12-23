# Fixtures are functions which runs before each test function

import pytest

@pytest.fixture()
def setup():
    print("Fixture ran 1st")
    # for any command to be in the end of each test, use yield
    yield
    print("This fixture yield will run in the end")

def test_10thtest(setup):
    print("10th test ran 2nd")

def test_11thtest(setup):
    print("11th test ran 3rd")

# suppose we are testing login functionality, we will not have to recall driver, url etc everytime