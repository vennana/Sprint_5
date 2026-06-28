import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import Locators


def test_registration_existing_user(driver):
    wait = WebDriverWait(driver, 10)
    
    driver.get("https://qa-desk.education-services.ru/")
    
    login_button = wait.until(EC.element_to_be_clickable(Locators.LOGIN_BUTTON))
    login_button.click()
    
    no_account_button = wait.until(EC.element_to_be_clickable(Locators.NO_ACCOUNT_BUTTON))
    no_account_button.click()
    
    email = wait.until(EC.visibility_of_element_located(Locators.REG_EMAIL_INPUT))
    email.send_keys("user_1234@example.com")
    
    password = driver.find_element(*Locators.REG_PASSWORD_INPUT)
    password.send_keys("Test123456")
    
    confirm_password = driver.find_element(*Locators.REG_CONFIRM_PASSWORD_INPUT)
    confirm_password.send_keys("Test123456")
    
    create_button = wait.until(EC.element_to_be_clickable(Locators.CREATE_ACCOUNT_BUTTON))
    create_button.click()
    
    email_element = wait.until(EC.visibility_of_element_located(Locators.REG_EMAIL_INPUT))
    class_email = email_element.get_attribute("class")
    assert "error" in class_email.lower() or "invalid" in class_email.lower(), "Поле Email не выделено красным"
    
    password_element = driver.find_element(*Locators.REG_PASSWORD_INPUT)
    class_password = password_element.get_attribute("class")
    assert "error" in class_password.lower() or "invalid" in class_password.lower(), "Поле Пароль не выделено красным"
    
    confirm_element = driver.find_element(*Locators.REG_CONFIRM_PASSWORD_INPUT)
    class_confirm = confirm_element.get_attribute("class")
    assert "error" in class_confirm.lower() or "invalid" in class_confirm.lower(), "Поле Повторите пароль не выделено красным"
    
    error_message = wait.until(EC.visibility_of_element_located(Locators.ERROR_MESSAGE))
    assert error_message.is_displayed(), "Сообщение об ошибке не отображается"