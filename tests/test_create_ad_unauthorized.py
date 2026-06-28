import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import Locators


def test_create_ad_unauthorized_user(driver):
    wait = WebDriverWait(driver, 10)
    
    driver.get("https://qa-desk.education-services.ru/")
    
    create_ad_button = wait.until(EC.element_to_be_clickable(Locators.CREATE_AD_BUTTON))
    create_ad_button.click()
    
    modal_title = wait.until(EC.visibility_of_element_located(Locators.MODAL_TITLE))
    assert modal_title.is_displayed(), "Модальное окно с заголовком не отображается"