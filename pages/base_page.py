from pages.actions import PageAction


class BasePage(PageAction):
    def __init__(self, page):
        super().__init__(page)
        self.home_url = "https://dev-cinescope.coconutqa.ru/"
