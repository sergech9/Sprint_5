from locators import Locators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import random

class TestRegister:
    def test_register_new_user(self, driver):
        driver.get('https://qa-desk.stand.praktikum-services.ru/')

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.LOGIN_AND_REGISTER_BUTTON))
        driver.find_element(*Locators.LOGIN_AND_REGISTER_BUTTON).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.NONE_ACCAUNT_BUTTON))
        driver.find_element(*Locators.NONE_ACCAUNT_BUTTON).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.EMAIL_REGISTER_FIELD))
        driver.find_element(*Locators.EMAIL_REGISTER_FIELD).send_keys(f'ABOBA{random.randint(1,9999)}@aboba.com')

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.PASSWORD_REGISTER_FIELD))
        driver.find_element(*Locators.PASSWORD_REGISTER_FIELD).send_keys('ABOBA')
        
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.PASSWORD_SUBMIT_REGISTER_FIELD))
        driver.find_element(*Locators.PASSWORD_SUBMIT_REGISTER_FIELD).send_keys('ABOBA')

        WebDriverWait(driver, 5).until(EC.element_to_be_clickable(Locators.CREATE_ACCOUNT_BUTTON))
        driver.find_element(*Locators.CREATE_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 5).until(EC.element_to_be_clickable(Locators.CREATE_LISTING_BUTTON))

        #При регистрации url остаётся https://qa-desk.stand.praktikum-services.ru/regiatration, поэтому проверяю через кликабельность кнопки "Разместить объявление"
        assert WebDriverWait(driver, 5).until(EC.element_to_be_clickable(Locators.CREATE_LISTING_BUTTON))
        assert WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.USER_AVATAR))
        assert WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.USER_NAME)).text == 'User.' 
        
    def test_register_new_user_incorrect_email(self, driver):
        driver.get('https://qa-desk.stand.praktikum-services.ru/')

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.LOGIN_AND_REGISTER_BUTTON))
        driver.find_element(*Locators.LOGIN_AND_REGISTER_BUTTON).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.NONE_ACCAUNT_BUTTON))
        driver.find_element(*Locators.NONE_ACCAUNT_BUTTON).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.EMAIL_REGISTER_FIELD))
        driver.find_element(*Locators.EMAIL_REGISTER_FIELD).send_keys(f'ABOBA{random.randint(1,9999)}')

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.PASSWORD_REGISTER_FIELD))
        driver.find_element(*Locators.PASSWORD_REGISTER_FIELD).send_keys('ABOBA')
        
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.PASSWORD_SUBMIT_REGISTER_FIELD))
        driver.find_element(*Locators.PASSWORD_SUBMIT_REGISTER_FIELD).send_keys('ABOBA')

        WebDriverWait(driver, 5).until(EC.element_to_be_clickable(Locators.CREATE_ACCOUNT_BUTTON))
        driver.find_element(*Locators.CREATE_ACCOUNT_BUTTON).click()

        assert WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.ERROR_MESSAGE_INCORRECT_EMAIL)).text == 'Ошибка'
        assert WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.ERROR_EMAIL_REGISTER_FIELD))
        assert WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.ERROR_PASSWORD_REGISTER_FIELD))
        assert WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.ERROR_SUBMIT_PASSWORD_REGISTER_FIELD))

    def test_register_existing_user(self, driver):
        driver.get('https://qa-desk.stand.praktikum-services.ru/')

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.LOGIN_AND_REGISTER_BUTTON))
        driver.find_element(*Locators.LOGIN_AND_REGISTER_BUTTON).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.NONE_ACCAUNT_BUTTON))
        driver.find_element(*Locators.NONE_ACCAUNT_BUTTON).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.EMAIL_REGISTER_FIELD))
        driver.find_element(*Locators.EMAIL_REGISTER_FIELD).send_keys('ABOBA001@aboba.com')

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.PASSWORD_REGISTER_FIELD))
        driver.find_element(*Locators.PASSWORD_REGISTER_FIELD).send_keys('aboba')
        
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.PASSWORD_SUBMIT_REGISTER_FIELD))
        driver.find_element(*Locators.PASSWORD_SUBMIT_REGISTER_FIELD).send_keys('aboba')

        WebDriverWait(driver, 5).until(EC.element_to_be_clickable(Locators.CREATE_ACCOUNT_BUTTON))
        driver.find_element(*Locators.CREATE_ACCOUNT_BUTTON).click()

        assert WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.ERROR_MESSAGE_INCORRECT_EMAIL)).text == 'Ошибка'
        assert WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.ERROR_EMAIL_REGISTER_FIELD))
        assert WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.ERROR_PASSWORD_REGISTER_FIELD))
        assert WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.ERROR_SUBMIT_PASSWORD_REGISTER_FIELD))
