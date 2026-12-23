# to get any css property
# inspect the webpage, click ' select and element' then hover on the element then styles. there will be colors etc
# color, background, corder-color all are css properties


from selenium import webdriver
from selenium.webdriver.support.color import Color
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")

home_button_rgb = driver.find_element(By.XPATH, "//button[@class= 'btn btn-primary'][1]").value_of_css_property('background-color')
home_button_hex = Color.from_string(home_button_rgb).hex

print(home_button_hex)