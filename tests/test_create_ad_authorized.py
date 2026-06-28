import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import Locators


def test_create_ad_authorized_user(driver):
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
    
    # Создание объявления
    create_ad_button = wait.until(EC.element_to_be_clickable(Locators.CREATE_AD_BUTTON))
    create_ad_button.click()
    
    title = wait.until(EC.visibility_of_element_located(Locators.TITLE_INPUT))
    title.send_keys("Тестовое объявление")
    
    description = driver.find_element(*Locators.DESCRIPTION_TEXTAREA)
    description.send_keys("Это тестовое описание товара")
    
    price = driver.find_element(*Locators.PRICE_INPUT)
    price.send_keys("1000")
    
    category_dropdown = wait.until(EC.element_to_be_clickable(Locators.CATEGORY_DROPDOWN))
    category_dropdown.click()
    category_option = wait.until(EC.element_to_be_clickable(Locators.CATEGORY_OPTION))
    category_option.click()
    
    city_dropdown = wait.until(EC.element_to_be_clickable(Locators.CITY_DROPDOWN))
    city_dropdown.click()
    city_option = wait.until(EC.element_to_be_clickable(Locators.CITY_OPTION))
    city_option.click()
    
    condition_radio = wait.until(EC.element_to_be_clickable(Locators.CONDITION_RADIO))
    condition_radio.click()
    
    publish_button = wait.until(EC.element_to_be_clickable(Locators.PUBLISH_BUTTON))
    publish_button.click()
    
    # Переход в профиль
    avatar = wait.until(EC.element_to_be_clickable(Locators.USER_AVATAR))
    avatar.click()
    
    # Проверка
    my_ads_title = wait.until(EC.visibility_of_element_located(Locators.MY_ADS_TITLE))
    assert my_ads_title.is_displayed(), "Блок 'Мои объявления' не отображается"
    
    ad_title = wait.until(EC.visibility_of_element_located(Locators.AD_TITLE))
    assert ad_title.is_displayed(), "Созданное объявление не отображается в блоке 'Мои объявления'"