import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import Locators


def test_user_login(driver):
    wait = WebDriverWait(driver, 10)
    
    driver.get("https://qa-desk.education-services.ru/")
    
    login_button = wait.until(EC.element_to_be_clickable(Locators.LOGIN_BUTTON))
    login_button.click()
    
    email = wait.until(EC.visibility_of_element_located(Locators.EMAIL_INPUT))
    email.send_keys("user_1234@example.com")
    
    password = driver.find_element(*Locators.PASSWORD_INPUT)
    password.send_keys("Test123456")
    
    submit_button = wait.until(EC.element_to_be_clickable(Locators.SUBMIT_BUTTON))
    submit_button.click()
    
    wait.until(EC.url_contains("qa-desk.education-services.ru"))
    
    avatar = wait.until(EC.visibility_of_element_located(Locators.USER_AVATAR))
    assert avatar.is_displayed(), "Аватар не отображается"
    
    user_name = wait.until(EC.visibility_of_element_located(Locators.USER_NAME))
    assert user_name.is_displayed(), "Имя User не отображается"