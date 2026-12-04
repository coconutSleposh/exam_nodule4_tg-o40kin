import allure

from pages.base_page import BasePage


class CinescopeMoviePage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.url = f"{self.home_url}movies/24448"
        self.review_input = '[data-qa-id="movie_review_input"]'
        self.submit_review_button = 'button:has-text("Отправить")'

    def open(self):
        self.open_url(self.url)

    @allure.step("Оставление отзыва под фильмом")
    def leave_review(self, review: str):
        self.enter_text(self.review_input, review)
        self.click(self.submit_review_button)
