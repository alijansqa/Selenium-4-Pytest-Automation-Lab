# For running only one Test case from many


import pytest

class Testdemo:

    @pytest.mark.Reg  # this makes pytest run only this TC.
    # Modify run config and add '-m Reg in additional arguments
    # i-e -m Reg

    def test01(self):
        print(1,2,3)

    def test02(self):
        print(4,5,6)
