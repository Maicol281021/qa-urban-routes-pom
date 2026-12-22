
from selenium import webdriver
import data
from helpers import retrieve_phone_code
from pages import UrbanRoutesPage


class TestUrbanRoutes:

    @classmethod
    def setup_class(cls):
        options = webdriver.ChromeOptions()

        options.set_capability(
            "goog:loggingPrefs",
            {"performance": "ALL"}
        )

        cls.driver = webdriver.Chrome(options=options)
        cls.driver.maximize_window()
        cls.driver.get(data.URBAN_ROUTES_URL)

        cls.page = UrbanRoutesPage(cls.driver)

    def test_set_route(self):
        self.page.set_route(
            data.ADDRESS_FROM,
            data.ADDRESS_TO
        )

        assert self.driver.find_element(
            *UrbanRoutesPage.FROM_FIELD
        ).get_property("value") == data.ADDRESS_FROM

        assert self.driver.find_element(
            *UrbanRoutesPage.TO_FIELD
        ).get_property("value") == data.ADDRESS_TO

    def test_select_plan(self):
        self.page.select_plan()

        assert self.page.get_selected_tariff() == "Comfort"

    def test_fill_phone_number(self):

        self.page.fill_phone_number(data.PHONE_NUMBER)
        code = retrieve_phone_code(self.driver)
        self.page.fill_sms_code(code)

        assert self.page.get_saved_phone() == data.PHONE_NUMBER

    def test_fill_card(self):
        self.page.fill_card(
            data.CARD_NUMBER,
            data.CARD_CODE
        )

        assert self.page.get_saved_payment_method() != ""

    def test_comment_for_driver(self):
        self.page.comment_for_driver(data.MESSAGE_FOR_DRIVER)

        comment = self.driver.find_element(
            *UrbanRoutesPage.COMMENT_FIELD
        ).get_property("value")

        assert comment == data.MESSAGE_FOR_DRIVER

    def test_order_blanket_and_handkerchiefs(self):
        self.page.order_blanket_and_handkerchiefs()

        blanket_status = self.driver.find_element(
            *UrbanRoutesPage.BLANKET_SWITCH_STATUS
        )

        assert blanket_status.is_selected()

    def test_order_2_ice_creams(self):
        self.page.order_ice_cream()

        assert self.page.get_ice_cream_quantity() == "2"

    def test_car_search_model_appears(self):
        self.page.click_order_taxi()

        assert self.page.is_car_search_modal_visible()

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
