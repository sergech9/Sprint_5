from locators import Locators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import random 
from selenium.common.exceptions import TimeoutException
from selenium.webdriver import ActionChains

def scroll_to_last_listing(driver):
    while True:
        try: 
            WebDriverWait(driver, 2).until(EC.element_to_be_clickable(Locators.MY_LISTING_ARROW_RIGHT)).click()
        except TimeoutException:
            break

class TestListing:

    def test_create_ad_unauthorized_user(self, driver):
        driver.get('https://qa-desk.stand.praktikum-services.ru/')

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.CREATE_LISTING_BUTTON))
        driver.find_element(*Locators.CREATE_LISTING_BUTTON).click()

        assert WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.CREATE_LISTING_UNAUTHORIZE_ERROR)).text == 'Чтобы разместить объявление, авторизуйтесь'

    def test_create_ad_authorized_user(self, driver):
        driver.get('https://qa-desk.stand.praktikum-services.ru/')

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.LOGIN_AND_REGISTER_BUTTON))
        driver.find_element(*Locators.LOGIN_AND_REGISTER_BUTTON).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.EMAIL_LOGIN_FIELD))
        driver.find_element(*Locators.EMAIL_LOGIN_FIELD).send_keys('ABOBA001@aboba.com')

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.PASSWORD_LOGIN_FIELD))
        driver.find_element(*Locators.PASSWORD_LOGIN_FIELD).send_keys('aboba')

        WebDriverWait(driver, 5).until(EC.element_to_be_clickable(Locators.LOGIN_BUTTON))
        driver.find_element(*Locators.LOGIN_BUTTON).click()

        create_listing = WebDriverWait(driver, 5).until(EC.element_to_be_clickable(Locators.CREATE_LISTING_BUTTON))
        actions = ActionChains(driver)
        actions.move_to_element(create_listing).click().perform()

        test_title = f'Тачка{random.randint(1,999)}'
        WebDriverWait(driver, 5).until(EC.presence_of_element_located(Locators.TITLE_INPUT))
        driver.find_element(*Locators.TITLE_INPUT).send_keys(test_title)

        WebDriverWait(driver, 5).until(EC.presence_of_element_located(Locators.CATEGORY_DROPDOWN))
        driver.find_element(*Locators.CATEGORY_DROPDOWN).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.CATEGORY_DROPDOWN_OPTION))
        driver.find_element(*Locators.CATEGORY_DROPDOWN_OPTION).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.CITY_DROPDOWN))
        driver.find_element(*Locators.CITY_DROPDOWN).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.CITY_DROPDOWN_OPTION))
        driver.find_element(*Locators.CITY_DROPDOWN_OPTION).click()

        WebDriverWait(driver, 5).until(EC.presence_of_element_located(Locators.RADIO_USED_INPUT))
        driver.find_element(*Locators.RADIO_USED_INPUT).click()

        publish_button = WebDriverWait(driver, 5).until(EC.element_to_be_clickable(Locators.PUBLISH_BUTTON))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});",publish_button)
        driver.execute_script("arguments[0].click();", publish_button)

        WebDriverWait(driver, 5).until(EC.element_to_be_clickable(Locators.CREATE_LISTING_BUTTON))

        avatar = WebDriverWait(driver, 5).until(EC.element_to_be_clickable(Locators.USER_AVATAR))
        actions = ActionChains(driver)
        actions.move_to_element(avatar).click().perform()

        arrow_right = WebDriverWait(driver, 5).until(EC.element_to_be_clickable(Locators.MY_LISTING_ARROW_RIGHT))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});",arrow_right)
        
        scroll_to_last_listing(driver)

        assert test_title == WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.LAST_CARD_TITLE)).text
