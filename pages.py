
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

class UrbanRoutesPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)



    FROM_FIELD = (By.ID, 'from')
    TO_FIELD = (By.ID, 'to')

    COMFORT_TARIFF = (
        By.XPATH, '//div[contains(text(), "Comfort")]'
    )

    ORDER_TAXI_BUTTON = (
        By.XPATH, '//button[contains(text(), "Pedir un taxi")]'
    )

    SELECTED_TARIFF = (
        By.XPATH,
        '//div[@class="tcard active"]//div[@class="tcard-title"]'
    )

    PHONE_MODAL_BUTTON = (
        By.XPATH,
        '//div[@class="np-button"]//div[contains(text(), "Número de teléfono")]'
    )

    PHONE_FIELD = (By.ID, 'phone')
    PHONE_NEXT_BUTTON = (By.CSS_SELECTOR, '.full')
    SMS_CODE_FIELD = (By.ID, 'code')

    SMS_CONFIRM_BUTTON = (
        By.XPATH, '//button[contains(text(), "Confirmar")]'
    )

    SAVED_PHONE = (By.CLASS_NAME, 'np-text')

    PAYMENT_MODAL_BUTTON = (
        By.XPATH,
        '//div[@class="pp-button filled"]//div[contains(text(), "Método de pago")]'
    )

    ADD_CARD_BUTTON = (
        By.XPATH, '//div[contains(text(), "Agregar tarjeta")]'
    )

    CARD_NUMBER_FIELD = (By.ID, 'number')

    CARD_CODE_FIELD = (
        By.XPATH,
        '//input[@class="card-input" and @id="code"]'
    )

    ADD_CARD_CONFIRM_BUTTON = (
        By.XPATH, '//button[contains(text(), "Agregar")]'
    )

    CLOSE_CARD_MODAL_BUTTON = (
        By.XPATH,
        '//div[@class="payment-picker open"]//button[@class="close-button section-close"]'
    )

    SAVED_PAYMENT_METHOD = (By.CLASS_NAME, 'pp-value-text')

    COMMENT_FIELD = (By.ID, 'comment')

    BLANKET_SWITCH = (By.CLASS_NAME, 'switch')
    BLANKET_SWITCH_STATUS = (By.CLASS_NAME, 'switch-input')

    ICE_CREAM_PLUS_BUTTON = (By.CLASS_NAME, 'counter-plus')
    ICE_CREAM_QUANTITY = (By.CLASS_NAME, 'counter-value')

    ORDER_BUTTON = (By.CLASS_NAME, 'smart-button-wrapper')
    CAR_SEARCH_MODAL = (By.CLASS_NAME, 'order-body')



    def set_route(self, from_address, to_address):
        from_field = self.wait.until(
            EC.visibility_of_element_located(self.FROM_FIELD)
        )
        from_field.send_keys(from_address)

        to_field = self.wait.until(
            EC.visibility_of_element_located(self.TO_FIELD)
        )
        to_field.send_keys(to_address)

    def select_plan(self):
        self.wait.until(
            EC.element_to_be_clickable(self.ORDER_TAXI_BUTTON)
        ).click()

        self.wait.until(
            EC.element_to_be_clickable(self.COMFORT_TARIFF)
        ).click()

    def fill_phone_number(self, phone):
        self.wait.until(
            EC.element_to_be_clickable(self.PHONE_MODAL_BUTTON)
        ).click()

        phone_field = self.wait.until(
            EC.visibility_of_element_located(self.PHONE_FIELD)
        )
        phone_field.send_keys(phone)

        self.wait.until(
            EC.element_to_be_clickable(self.PHONE_NEXT_BUTTON)
        ).click()

    def fill_sms_code(self, sms_code):
        code_field = self.wait.until(
            EC.visibility_of_element_located(self.SMS_CODE_FIELD)
        )
        code_field.send_keys(sms_code)

        self.wait.until(
            EC.element_to_be_clickable(self.SMS_CONFIRM_BUTTON)
        ).click()

    def fill_card(self, card_number, card_code):
        self.wait.until(
            EC.element_to_be_clickable(self.PAYMENT_MODAL_BUTTON)
        ).click()

        self.wait.until(
            EC.element_to_be_clickable(self.ADD_CARD_BUTTON)
        ).click()

        number_field = self.wait.until(
            EC.visibility_of_element_located(self.CARD_NUMBER_FIELD)
        )
        number_field.send_keys(card_number)

        code_field = self.wait.until(
            EC.visibility_of_element_located(self.CARD_CODE_FIELD)
        )
        code_field.send_keys(card_code)
        code_field.send_keys(Keys.TAB)

        self.wait.until(
            EC.element_to_be_clickable(self.ADD_CARD_CONFIRM_BUTTON)
        ).click()

        self.wait.until(
            EC.element_to_be_clickable(self.CLOSE_CARD_MODAL_BUTTON)
        ).click()

    def comment_for_driver(self, message):
        comment_field = self.wait.until(
            EC.visibility_of_element_located(self.COMMENT_FIELD)
        )
        comment_field.send_keys(message)

    def order_blanket_and_handkerchiefs(self):
        blanket = self.wait.until(
            EC.element_to_be_clickable(self.BLANKET_SWITCH)
        )
        blanket.click()

    def order_ice_cream(self):
        for i in range(2):
            self.wait.until(
                EC.element_to_be_clickable(self.ICE_CREAM_PLUS_BUTTON)
            ).click()

    def click_order_taxi(self):
        self.wait.until(
            EC.element_to_be_clickable(self.ORDER_BUTTON)
        ).click()



    def get_selected_tariff(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.SELECTED_TARIFF)
        ).text

    def get_saved_phone(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.SAVED_PHONE)
        ).text

    def get_saved_payment_method(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.SAVED_PAYMENT_METHOD)
        ).text

    def get_ice_cream_quantity(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.ICE_CREAM_QUANTITY)
        ).text

    def get_from_address(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.FROM_FIELD)
        ).get_property("value")

    def get_to_address(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.TO_FIELD)
        ).get_property("value")

    def get_comment(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.COMMENT_FIELD)
        ).get_property("value")

    def is_blanket_selected(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.BLANKET_SWITCH_STATUS)
        ).is_selected()


    def is_car_search_modal_visible(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.CAR_SEARCH_MODAL)
        ).is_displayed()
