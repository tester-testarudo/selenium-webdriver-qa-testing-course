
from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep

driver = webdriver.Chrome()
driver.get("https://blazedemo.com/")
driver.find_element(By.XPATH, "//h2[text()='Choose your destination city:']")
driver.find_element(By.XPATH, "//select[@name='fromPort']")
driver.find_element(By.XPATH, "//a[contains(text(),'destination of the')]")
sleep(2)
driver.quit()
