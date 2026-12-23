# Now to implement the logclass we import class from logfile and its function

from logfile import logclass

class TestExample(logclass):
    def test_1st(self):
        log = self.getlogs()
        # now we write log info
        log.info("My 1st test case")
        log.info("Test case is now starting")
        if 'Aliz' in 'Ali Jan':    # it will fail
            assert True
            log.info("Test case passed")
        else:
            log.error("Test case failed")
            assert False

# logs append
# now when we enter pytest --html=myreport.html, it will include logs too in report