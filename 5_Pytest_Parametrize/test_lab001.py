# @pytest.mark.parametrize('count', [1,2,3])
# when we have same test case twice with different parameters in them
# so instead of writing test case for each of them you can choose pytest parametrize

import pytest

# 1st way
class Testparametrize:

    @pytest.mark.parametrize('count', [123, 456])  # count is variable and 123 is its value, we will put both TC values here
    def test01(self, count):
        print(count)

    # we won't need this code
    # def test01(self):
    #     print(456)


# 2nd way
# make a variable and store values in it then call it

count_list = [123, 456]
class Testparametrize:

    @pytest.mark.parametrize('count', count_list)  # count is variable and 123 is its value, we will put both TC values here
    def test03(self, count):
        print(count)


# 3rd way
# when we have to make pairs
# for key-pair values


count_list = [123, 456] # there will be 6 test cases
class Testparametrize:

    @pytest.mark.parametrize('count', count_list)
    @pytest.mark.parametrize('var', ['a','b','c']) # a, b, c each will run both count list values i-e a-123 a-456 so on
    def test03(self, count, var):
        print(str(count) + var )