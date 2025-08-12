
from selenium.webdriver.common.by import By
from time import sleep

def test_purchase_a_ticket(driver):
    driver.get("https://blazedemo.com")
    select_from_port = driver.find_element(By.XPATH,"//select[@name='fromPort']")
    select_from_port.click()
    from_port = driver.find_element(By.XPATH, "//option[text()='Philadelphia']")
    from_port.click()
    select_destiny = driver.find_element(By.XPATH,"//select[@name='toPort']")
    select_destiny.click()
    destiny = driver.find_element(By.XPATH, "//option[text()='Buenos Aires']")
    destiny.click()
    submit_button = driver.find_element(By.XPATH, "//input[@type='submit']")
    submit_button.click()
    choose_ticket = driver.find_element(By.XPATH, "(//input[@value='Choose This Flight'])[1]")
    choose_ticket.click()
    name = driver.find_element(By.ID, "inputName")
    name.send_keys("Manuel")
    address = driver.find_element(By.ID, "address")
    address.send_keys("Calle 5L")
    city = driver.find_element(By.ID, "city")
    city.send_keys("Barcelona")
    state = driver.find_element(By.ID, "state")
    state.send_keys("Barcelona")
    zip_code = driver.find_element(By.ID, "zipCode")
    zip_code.send_keys("00911")
    credit_card = driver.find_element(By.ID, "creditCardNumber")
    credit_card.send_keys("4154784859874587")
    credit_card_month = driver.find_element(By.ID, "creditCardMonth")
    credit_card_month.clear()
    credit_card_month.send_keys("12")
    credit_card_year = driver.find_element(By.ID, "creditCardYear")
    credit_card_year.clear()
    credit_card_year.send_keys("2030")
    name_on_card = driver.find_element(By.ID, "nameOnCard")
    name_on_card.clear()
    name_on_card.send_keys("Manuel Ledezma")
    purchase_flight = driver.find_element(By.XPATH,"//input[@value='Purchase Flight']")
    purchase_flight.click()
    assert "Thank you for your purchase today!" in driver.page_source, "El mensaje no fue encontrado"
    
def test_visit_web(driver):
    driver.get("https://blazedemo.com")
    sleep(2)
    assert "BlazeDemo" in driver.title, "La pagina principal no se encuentra"