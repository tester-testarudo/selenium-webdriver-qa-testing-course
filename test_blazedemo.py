
from selenium.webdriver.common.by import By
import csv
from pathlib import Path
import pytest
from time import sleep

def leer_datos():
    path = Path(__file__).parent / "data.csv"
    with open(path, newline="", encoding='utf-8') as file_csv:
        lector = csv.DictReader(file_csv)
        return [
            (fila['name'],
             fila['address'],
             fila['city'],
             fila['state'],
             fila['zip_code'],
             fila['card_number'],
             fila['card_month'],
             fila['card_year'],
             fila['name_on_card'])
             for fila in lector
        ]
   
@pytest.mark.parametrize("name,address,city,state,zip_code,card_number,card_month,card_year,name_on_card", leer_datos())


def test_purchase_a_ticket(driver,name,address,city,state,zip_code,card_number,card_month,card_year,name_on_card):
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
    name_user = driver.find_element(By.ID, "inputName")
    name_user.send_keys(name)
    address_user = driver.find_element(By.ID, "address")
    address_user.send_keys(address)
    city_user = driver.find_element(By.ID, "city")
    city_user.send_keys(city)
    state_user = driver.find_element(By.ID, "state")
    state_user.send_keys(state)
    zip_code_user = driver.find_element(By.ID, "zipCode")
    zip_code_user.send_keys(zip_code)
    credit_card_user = driver.find_element(By.ID, "creditCardNumber")
    credit_card_user.send_keys(card_number)
    credit_card_month = driver.find_element(By.ID, "creditCardMonth")
    credit_card_month.clear()
    credit_card_month.send_keys(card_month)
    credit_card_year = driver.find_element(By.ID, "creditCardYear")
    credit_card_year.clear()
    credit_card_year.send_keys(card_year)
    name_on_card_user = driver.find_element(By.ID, "nameOnCard")
    name_on_card_user.clear()
    name_on_card_user.send_keys(name_on_card)
    purchase_flight = driver.find_element(By.XPATH,"//input[@value='Purchase Flight']")
    purchase_flight.click()
    assert "Thank you for your purchase today!" in driver.page_source, "El mensaje no fue encontrado"

def test_visit_web(driver):
    driver.get("https://blazedemo.com")
    sleep(2)
    assert "BlazeDemo" in driver.title, "La pagina principal no se encuentra"