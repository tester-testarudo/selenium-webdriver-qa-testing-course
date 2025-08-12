from selenium.webdriver.common.by import By

class PurchasePage:

    def __init__(self, driver):
        self.driver = driver

    
    def complete_form(self,name,address,city,state,zip_code,card_number,card_month,card_year,name_on_card):
        name_user = self.driver.find_element(By.ID, "inputName")
        name_user.send_keys(name)
        address_user = self.driver.find_element(By.ID, "address")
        address_user.send_keys(address)
        city_user = self.driver.find_element(By.ID, "city")
        city_user.send_keys(city)
        state_user = self.driver.find_element(By.ID, "state")
        state_user.send_keys(state)
        zip_code_user = self.driver.find_element(By.ID, "zipCode")
        zip_code_user.send_keys(zip_code)
        credit_card = self.driver.find_element(By.ID, "creditCardNumber")
        credit_card.send_keys(card_number)
        credit_card_month = self.driver.find_element(By.ID, "creditCardMonth")
        credit_card_month.clear()
        credit_card_month.send_keys(card_month)
        credit_card_year = self.driver.find_element(By.ID, "creditCardYear")
        credit_card_year.clear()
        credit_card_year.send_keys(card_year)
        name_on_card_user = self.driver.find_element(By.ID, "nameOnCard")
        name_on_card_user.clear()
        name_on_card_user.send_keys(name_on_card)

    def buy_button(self):
        purchase_flight = self.driver.find_element(By.XPATH,"//input[@value='Purchase Flight']")
        purchase_flight.click()