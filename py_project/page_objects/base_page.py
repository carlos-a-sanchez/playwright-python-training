import playwright.sync_api import Page, Locator

classs BasePage:

    def _init_ (self, page: Page):
        self.page = page

    def safe_execution (self, action, action_name: str, *args):
        try:
            #log
            action(*args)
        except Exception as e:
            #log
            #screenshot
            raise

    def click_element (self, locator:Locator):
        self.safe_execution(locator.click, "click_element")

    def type_text(self, locator:Locator, text:str):
        self.safe_execution(locator.click, "type_text", text)

        