from selenium.webdriver.common.by import By

class ConfirmationPage:

    def __init__(self, driver):
        self.driver = driver

    def confirme_message(self) -> bool:
        assert "Thank you for your purchase today!" in self.driver.page_source, "El mensaje no fue encontrado"