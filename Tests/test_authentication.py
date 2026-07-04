from Pages.authentication import AuthenticationLocator, AuthenticationPage
from Testdata import USER_DATA, add_registered_user_to_memory


class TestAuthentication:

    def test_register_user(self, page):
        """Test user registration functionality with dynamic data."""
        auth_page = AuthenticationPage(page)
        auth_page.click_register()
        auth_page.register_user(USER_DATA)

        assert "Your registration completed" in page.locator(
            AuthenticationLocator.divRegistrationSuccess
        ).text_content()
        add_registered_user_to_memory(dict(USER_DATA))

    def test_login_user(self, page):
        """Test login functionality for the same registered user."""
        auth_page = AuthenticationPage(page)
        auth_page.click_login()
        auth_page.login_user(USER_DATA)

        assert page.locator(AuthenticationLocator.btnLogout).is_visible()

    def test_register_user_with_empty_fields_shows_validation_errors(self, page):
        """Verify that empty registration submission shows validation errors."""
        auth_page = AuthenticationPage(page)
        auth_page.click_register()
        auth_page.submit_registration()

        error_messages = page.locator(AuthenticationLocator.fieldValidationErrors).all_text_contents()
        expected_messages = [
            "First name is required.",
            "Last name is required.",
            "Email is required.",
            "Password is required.",
        ]

        for message in expected_messages:
            assert message in error_messages

    def test_register_user_with_invalid_email_shows_validation_error(self, page):
        """Verify that invalid email format shows a validation error."""
        auth_page = AuthenticationPage(page)
        auth_page.click_register()
        auth_page.select_gender("Male")
        auth_page.fill_personal_details("Test", "User", "invalid-email")
        auth_page.fill_password("Password123!", "Password123!")
        auth_page.submit_registration()

        error_messages = page.locator(AuthenticationLocator.fieldValidationErrors).all_text_contents()
        assert "Wrong email" in error_messages

    def test_register_user_with_mismatched_password_shows_validation_error(self, page):
        """Verify that mismatched password confirmation shows a validation error."""
        auth_page = AuthenticationPage(page)
        auth_page.click_register()
        auth_page.select_gender("Male")
        auth_page.fill_personal_details("Test", "User", "mismatch@example.com")
        auth_page.fill_password("Password123!", "Different123!")
        auth_page.submit_registration()

        error_messages = page.locator(AuthenticationLocator.fieldValidationErrors).all_text_contents()
        assert "The password and confirmation password do not match." in error_messages

    def test_intentional_failure_record_screenshot_and_video(self, page):
        """Intentional failing test that records a screenshot and video using Playwright."""
        # navigate to login page first
        page.goto("https://demowebshop.tricentis.com/login")
        # perform an invalid login to simulate failure
        page.fill("#Email", "nonexistent@example.com")
        page.fill("#Password", "wrong-password")
        page.click("input.button-1.login-button")

        # Intentionally fail the test so we can inspect saved artifacts in allure
        assert False, "Intentional failure to capture artifacts and verify reporting"
