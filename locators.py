from selenium.webdriver.common.by import By


class Locators:
    
    # Кнопка "Вход и регистрация"
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Вход и регистрация')]")
    
    # Кнопка "Разместить объявление"
    CREATE_AD_BUTTON = (By.XPATH, "//button[contains(text(), 'Разместить объявление')]")
    
    # Аватар пользователя
    USER_AVATAR = (By.XPATH, "//img[contains(@class, 'avatar')]")
    
    # Имя пользователя
    USER_NAME = (By.XPATH, "//h3[contains(@class, 'name')]")

    # Поля входа
    EMAIL_INPUT = (By.XPATH, "//input[@placeholder='Введите Email']")
    PASSWORD_INPUT = (By.XPATH, "//input[@placeholder='Пароль']")
    SUBMIT_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти')]")
    
    # Кнопка "Нет аккаунта"
    NO_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(), 'Нет аккаунта')]")
    
    # Кнопка "Выйти"
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(), 'Выйти')]")
    
    # Поля регистрации
    REG_EMAIL_INPUT = (By.XPATH, "//input[@placeholder='Введите Email']")
    REG_PASSWORD_INPUT = (By.XPATH, "//input[@placeholder='Пароль']")
    REG_CONFIRM_PASSWORD_INPUT = (By.XPATH, "//input[@placeholder='Повторите пароль']")
    
    # Кнопка "Создать аккаунт"
    CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(), 'Создать аккаунт')]")
    
    # Сообщение об ошибке
    ERROR_MESSAGE = (By.XPATH, "//*[contains(text(), 'Ошибка')]")
    
    # Заголовок формы регистрации
    REGISTER_TITLE = (By.XPATH, "//h1[contains(text(), 'Зарегистрироваться')]")
    
    # Поля формы создания объявления
    TITLE_INPUT = (By.XPATH, "//input[@placeholder='Название']")
    DESCRIPTION_TEXTAREA = (By.XPATH, "//textarea[@placeholder='Описание товара']")
    PRICE_INPUT = (By.XPATH, "//input[@placeholder='Стоимость']")
    
    # Dropdown Категория
    CATEGORY_DROPDOWN = (By.XPATH, "//input[@name='category']")
    CATEGORY_OPTION = (By.XPATH, "//span[contains(text(), 'Книги')]")
    
    # Dropdown Город
    CITY_DROPDOWN = (By.XPATH, "//input[@name='city']")
    CITY_OPTION = (By.XPATH, "//span[contains(text(), 'Санкт-Петербург')]")
    
    # RadioButton Состояние товара
    CONDITION_RADIO = (By.XPATH, "//input[@name='condition' and @value='Новый']")
    
    # Кнопка "Опубликовать"
    PUBLISH_BUTTON = (By.XPATH, "//button[contains(text(), 'Опубликовать')]")
    
    # Модальное окно для неавторизованного пользователя
    MODAL_TITLE = (By.XPATH, "//h1[contains(text(), 'Чтобы разместить объявление, авторизуйтесь')]")
    
    # Блок "Мои объявления"
    MY_ADS_TITLE = (By.XPATH, "//h2[contains(text(), 'Мои объявления')]")
    AD_TITLE = (By.XPATH, "//h2[contains(text(), 'Тестовое объявление')]")