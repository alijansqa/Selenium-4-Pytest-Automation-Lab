import pytest

@pytest.mark.runthis
def test_6thtest():
    print("6th test case")



# if you want to skip any specific file use: @pytest.mark.skip
@pytest.mark.skip
def test_7thtest():
    print("7th test case")



# if you want any script to not to show it failed use
@pytest.mark.xfail
def test_8thtest():
    assert 10==100, ("This eq is wrong")


# if you want to run a particular script
def test_9thtest():
    print("9th test case")

# run pytest -s -v 'file name'::'script test function name'
# i-e pytest -s -v test_lab4.py::test_9thtest