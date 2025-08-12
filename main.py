
from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep

driver = webdriver.Chrome()
driver.get("https://testertestarudo.com/")
# driver.find_element(By.LINK_TEXT, "Quiero transformar mi carrera")
# driver.find_element(By.PARTIAL_LINK_TEXT, "Quiero transformar")
driver.find_element(By.XPATH, "//a[text()='Quiero transformar mi carrera']")
driver.find_element(By.CLASS_NAME, "btn-cta")
driver.find_element(By.ID, "staff")
sleep(2)
driver.quit()
