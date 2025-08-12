
import csv
from pathlib import Path
import pytest
import allure
from pages.home_page import HomePage
from pages.confirmation_page import ConfirmationPage
from pages.flights_page import FlightsPage
from pages.purchase_page import PurchasePage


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



@allure.title("Compra de pasaje de aviòn")
@allure.description("Compra de pasaje de aviòn por medio de BlazeDemo")
@allure.tag("Smoke","Critical")
@allure.title("Compra de pasaje de aviòn")
def test_purchase_a_ticket(driver,name,address,city,state,zip_code,card_number,card_month,card_year,name_on_card):
    driver.get("https://blazedemo.com")
    home = HomePage(driver)
    home.select_destiny("Philadelphia","Buenos Aires")
    flights = FlightsPage(driver)
    flights.select_flight()
    purchase = PurchasePage(driver)
    purchase.complete_form(name,address,city,state,zip_code,card_number,card_month,card_year,name_on_card)
    purchase.buy_button()
    confirmation = ConfirmationPage(driver)
    confirmation.confirme_message()



@allure.title("Visita a la Pagina web")
@allure.description("Visita a la web de BlazeDemo")
@allure.tag("Smoke","Critical")
def test_visit_web(driver):
    driver.get("https://blazedemo.com")
    home = HomePage(driver)
    home.is_title_ok()