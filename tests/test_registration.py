import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import random

from locators import Locators


def test_user_registration(driver):
    wait = WebDriverWait(driver, 10)
    
    driver.get("https://qa-desk.education-services.ru/")
    
    login_button = wait.until(EC.element_to_be_clickable(Locators.LOGIN_BUTTON))
    login_button.click()
    
    no_account_button = wait.until(EC.element_to_be_clickable(Locators.NO_ACCOUNT_BUTTON))
    no_account_button.click()
    
    unique_email = f"user_{random.randint(1000, 9999)}@example.com"
    
    email = wait.until(EC.visibility_of_element_located(Locators.REG_EMAIL_INPUT))
    email.send_keys(unique_email)
    
    password = driver.find_element(*Locators.REG_PASSWORD_INPUT)
    password.send_keys("Test123456")
    
    confirm_password = driver.find_element(*Locators.REG_CONFIRM_PASSWORD_INPUT)
    confirm_password.send_keys("Test123456")
    
    create_button = wait.until(EC.element_to_be_clickable(Locators.CREATE_ACCOUNT_BUTTON))
    create_button.click()
    
    wait.until(EC.url_contains("qa-desk.education-services.ru"))
    
    avatar = wait.until(EC.visibility_of_element_located(Locators.USER_AVATAR))
    assert avatar.is_displayed(), "Аватар не отображается"
    
    user_name = wait.until(EC.visibility_of_element_located(Locators.USER_NAME))
    assert user_name.is_displayed(), "Имя User не отображается"