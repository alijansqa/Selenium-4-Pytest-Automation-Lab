# watch it after test_lab5_Fixtures.py

# Conftest is When we put fixture in a common place so that we can use it for other test cases
# so that we dont have to copy paste/write the fixture on each test
# name the folder confest.py
# use fixture function name in the tests i-e def test_1sttest(setup):

import pytest

@pytest.fixture(scope= "module")   # it will @pytest.fixture until you want to use scopes
def setup():
    print("Fixture ran 1st")
    # for any command to be in the end of each test, use yield
    yield
    print("Yield ran in the end")


# renaming report.html

def pytest_html_report_title(report):
    report.title = "Ali's Report"

    # now run the same previous command, it will modify the changes each time

# to modify the summary

def pytest_html_results_summary(prefix, summary, postfix):
    prefix.extend(["<p>wnfwkenwrjgnfnwdkfnrgjn</p>"])
    summary.extend(["<p>getgmtkhmrtmrgermgkrmg</p>"])
    postfix.extend(["<p>regergergmreferfregergg</p>"])


# For extra content
# to add any media, file, text, url etc

import pytest
import pytest_html

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    extras = getattr(report, "extras", [])
    if report.when == "call":
        # always add url to the report
        # main content goes here
        extras.append(pytest_html.extras.url("http://www.example.com/"))
        extras.append(pytest_html.extras.json({'name': 'Pytest'}))

        # below code works and add content if something fails
        xfail = hasattr(report, "wasxfail")
        if (report.skipped and xfail) or (report.failed and not xfail):
            # only add additional html on failure
            extras.append(pytest_html.extras.html("<div>Failed HTML Data</div>"))
            extras.append(pytest_html.extras.text('Simple text goes here'))
        report.extras = extras