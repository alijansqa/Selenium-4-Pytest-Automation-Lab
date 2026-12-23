# Now if we want to run one lab1 test and one test from lab2
# we will need to we will have to make a common expression
# we wil add 'ttt' in scripts we want to run
# then run pytest -k ttt -s in terminal


# You can also import pytest in the required files from which you want to run specific scripts
# and mark them with specific keyword
# then use -m in terminal in space of -k

import pytest
def test_4thtest():
    print("4th test case")

@pytest.mark.runthis
def test_5thtest():
    print("5th test case")

