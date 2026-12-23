'''Watch this after test_lab8_Pytest_HTML_Report.py file'''



# Logs is defined as records in Programming
# it contains info with the steps of test cases
# this log helps developers too to debug

# Code for the Log file

# import logging

# logger = logging.getLogger()
# filehandler = logging.FileHandler("logfile.log")
# formatter = logging.Formatter('%(asctime)s: %(levelname)s: %(module)s: %(funcName)s: %(message)s', datefmt='%d/%m/%Y %I:%M:%S %p')
# filehandler.setFormatter(formatter)
# logger.addHandler(filehandler)
# logger.setLevel(logging.DEBUG)
# logger.debug("Debug message")
# logger.info("Information regarding the test case")
# logger.warning("Test case pass but with a Warning message")
# logger.error("Test case fail")
# logger.critical("Important test case fail on which other test case depends")


# now we have to store it in the class to implement it in a function


import logging

class logclass:
    def getlogs(self):
        logger = logging.getLogger()
        # to put it in specific folder we put its path
        filehandler = logging.FileHandler("Logs\\logfile.log", mode='w') # by default mode is append now we made it write, it will remove previous logs
        formatter = logging.Formatter('%(asctime)s: %(levelname)s: %(module)s: %(funcName)s: %(message)s', datefmt='%d/%m/%Y %I:%M:%S %p')
        filehandler.setFormatter(formatter)
        logger.addHandler(filehandler)
        logger.setLevel(logging.DEBUG)
        # here the level is debug it means debug and its level above will show like info, message.
        # when we set it to warning then only the warning and levels above warning will show i-e warning, error, critical
        return logger


# now we will call this class in the required function
# lets jump to lab9