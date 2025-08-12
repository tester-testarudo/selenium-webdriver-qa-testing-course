from selenium.webdriver.common.by import By

class FlightsPage:

    def __init__(self, driver):
        self.driver = driver

    def select_flight(self):
        choose_ticket = self.driver.find_element(By.XPATH, "(//input[@value='Choose This Flight'])[1]")
        choose_ticket.click()