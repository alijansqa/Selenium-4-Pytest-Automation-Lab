# Suppose we have login functionality and it has 4 test cases
# so we will store it in class
# we are doing it to build framework

import pytest

@pytest.mark.usefixtures("setup")
class Test_login1:

    def test_12test(self):
        print("12 test case")

    def test_13test(self):
        print("13 test case")

    def test_14test(self):
        print("14 test case")


# Fixture Scope
# Fixtures are created when first requested by a test and destroyed based on their scope
# function : the default scope, fixture is destroyed at the end of test
# class : the fixture is destroyed during the teardown of the last test in the class
# module : the fixture is destroyed during the teardown of the last test in the module
# package : the fixture is destroyed during the teardown of the last test in the package
# session : the fixture is destroyed at the end if the test session

# we will add scope="class" in the pytest.fixture in the conftest file
# it will run 1st in class and at the end only

# now scope level module (python file)
# change scope to module in conftest file

class Test_login2:

    def test_15test(self):
        print("15 test case")

    def test_16test(self):
        print("16 test case")

    def test_17test(self):
        print("17 test case")