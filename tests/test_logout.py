from locators import Locators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestLogout:
    def test_logout(self, driver):
        driver.get('https://qa-desk.stand.praktikum-services.ru/')

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.LOGIN_AND_REGISTER_BUTTON))
        driver.find_element(*Locators.LOGIN_AND_REGISTER_BUTTON).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.EMAIL_LOGIN_FIELD))
        driver.find_element(*Locators.EMAIL_LOGIN_FIELD).send_keys(f'ABOBA001@aboba.com')

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.PASSWORD_LOGIN_FIELD))
        driver.find_element(*Locators.PASSWORD_LOGIN_FIELD).send_keys('aboba')

        WebDriverWait(driver, 5).until(EC.element_to_be_clickable(Locators.LOGIN_BUTTON))
        driver.find_element(*Locators.LOGIN_BUTTON).click()

        WebDriverWait(driver, 5).until(EC.element_to_be_clickable(Locators.LOGOUT_BUTTON))
        driver.find_element(*Locators.LOGOUT_BUTTON).click()

        assert WebDriverWait(driver, 5).until(EC.invisibility_of_element_located(Locators.USER_AVATAR))
        assert WebDriverWait(driver, 5).until(EC.invisibility_of_element_located(Locators.USER_NAME))
        assert WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.LOGIN_AND_REGISTER_BUTTON))