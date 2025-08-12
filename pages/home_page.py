from selenium.webdriver.common.by import By

class HomePage:

    def __init__(self, driver):
        self.driver = driver

    def select_destiny(self, origen, destino):
        select_from_port = self.driver.find_element(By.XPATH,"//select[@name='fromPort']")
        select_from_port.click()
        from_port = self.driver.find_element(By.XPATH, f"//option[text()='{origen}']")
        from_port.click()
        select_destiny = self.driver.find_element(By.XPATH,"//select[@name='toPort']")
        select_destiny.click()
        destiny = self.driver.find_element(By.XPATH, f"//option[text()='{destino}']")
        destiny.click()
        submit_button = self.driver.find_element(By.XPATH, "//input[@type='submit']")
        submit_button.click()

    def is_title_ok(self) -> bool:
        assert "BlazeDemo" in self.driver.title, "La pagina principal no se encuentra"
