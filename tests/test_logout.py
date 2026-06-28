import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import Locators


def test_user_logout(driver):
    wait = WebDriverWait(driver, 10)
    
    # Авторизация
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
    
    # Выход
    logout_button = wait.until(EC.element_to_be_clickable(Locators.LOGOUT_BUTTON))
    logout_button.click()
    
    # Проверка: аватар и имя исчезли
    avatars = driver.find_elements(*Locators.USER_AVATAR)
    assert len(avatars) == 0, "Аватар всё ещё отображается"
    
    user_names = driver.find_elements(*Locators.USER_NAME)
    assert len(user_names) == 0, "Имя User всё ещё отображается"
    
    # Проверка: появилась кнопка "Вход и регистрация"
    login_button_after_logout = wait.until(EC.visibility_of_element_located(Locators.LOGIN_BUTTON))
    assert login_button_after_logout.is_displayed(), "Кнопка 'Вход и регистрация' не отображается"