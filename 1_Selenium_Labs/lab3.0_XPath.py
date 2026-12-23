# --- XPATH LOCATORS CHEAT SHEET ---
# Attribute & Value:        //tagname[@attribute = 'value']
# text:                     //tagname[text() = 'type text here']
# Parents to child:         //tagname[@attribute = 'value']/tagname
# Parents to last child:    //tagname[@attribute = 'value']/tagname[last()]
# Grand parent to child:    //tagname[@attribute = 'value']/tagname/tagname
# Child to any ancestor:    //tagname[@attribute = 'value']/ancestor::tagname[@attribute = 'value']
# Starts with:              //tagname[starts-with(@attribute, 'starting values')]
# contains:                 //*tagname[contains(@attribute, 'value')]
# Starts with & contains:   //tagname[starts-with(@attribute, 'starting values') and contains(@attribute, 'value')]

# To check uniqueness from console, syntax => $x("//tagname[@attribute='value']")


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options


chrome_options = Options()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://rahulshettyacademy.com/AutomationPractice/")

# to check its uniqueness in console: syntax -> $x("//input[@value='radio1']")

# attribute & value
driver.find_element(By.XPATH, "//input[@value = 'radio1']").click()

# text
a = driver.find_element(By.XPATH, "//legend[text()= 'Suggession Class Example']").text
print(a)

# parent to child
# a html line code which can be expanded is a parent
# and line before that is a grandparent
# when child is not unique we test by parent
# checkbox example
driver.find_element(By.XPATH, "//label[@for= 'bmw']/input ").click()

# parent to any child
# dropdown example
driver.find_element(By.XPATH, "//select[@id= 'dropdown-class-example']/option[3]").click()


# for last
driver.find_element(By.XPATH, "//select[@id= 'dropdown-class-example']/option[last()]").click()

# for grandparent to child
#          Grandparent                          Parent   Child
#               |                                  |       |
# syntax -> //tagname[ @ attribute = 'value'] / tagname / tagname
# in html div is grandparent, fieldset is parent and below it is child(if there are two select the important one)
text_value = driver.find_element(By.XPATH, "//div[@class= 'right-align']/fieldset/legend").text
print(text_value)

# second example (web table). when you want to go through specific childs
# syntax -> //tagname[ @ attribute = 'value'] / tagname / tagname
x = driver.find_element(By.XPATH, "//div[@class='tableFixHead']/table/tbody/tr[5]/td[2]").text
print(x)

# child to ancestor ( unique child to ancestor, find unique child first)
# when parent or grandparent etc are not unique
# we can only take xpath of real parent branch (only parent of it not uncles or cousins)
#              child                                   parent
# syntax -> //tagname[@attribute = 'value']/ancestor::tagname[@attribute = 'value']
z = driver.find_element(By.XPATH, "//option[@value= 'option1']/ancestor::div[@class= 'cen-right-align']").text
print("Container:", z)


# starts-with
# for dynamic xpaths which are not static but keep changing after refreshing or closing and re opening
# if half values stay same and half keeps changing i-e option3 -> option remain same but number keeps
# changing we can still write xpath
#
# syntax -> //tagname[starts-with(@attribute, 'starting values')]
v = driver.find_element(By.XPATH, "//option[starts-with(@value, 'option')]").text
print(v)


# Contains (suggestion class example) empty box
# not like starts-with
# it's just that value should be in it hence Contains
# we use get attributec bc box is empty
# syntax -> //*tagname[contains(@attribute, 'value')]
w = driver.find_element(By.XPATH, "//*[contains(@class, 'npu')]").get_attribute('placeholder')
print(w)
# bc we used class, it will fetch whatever class came first in html`

# Starts with & contains
# syntax ->  //tagname[starts-with(@attribute, 'starting values') and contains(@attribute, 'value')]
q = driver.find_element(By.XPATH, "//input[starts-with(@id, 'displa') and contains(@placeholder, 'Hide/Sh')]").get_attribute('placeholder')
print(q)