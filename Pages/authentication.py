class AuthenticationLocator:
    """Locators for the authentication page elements."""

    btnRegister = "//a[text() = 'Register']"
    btnLogin = "//a[text() = 'Log in']"
    rdGenderMale = "#gender-male"
    rdGenderFemale = "#gender-female"
    txtFirstName = "#FirstName"
    txtLastName = "#LastName"
    txtEmail = "#Email"
    txtPassword = "#Password"
    txtConfirmPassword = "#ConfirmPassword"
    btnRegisterSubmit = "#register-button"
    divRegistrationSuccess = ".result"
    divRegistrationError = ".message-error"
    fieldValidationErrors = ".field-validation-error"

    # Login locators
    txtLoginEmail = "#Email"
    txtLoginPassword = "#Password"
    chkRememberMe = "#RememberMe"
    btnLoginSubmit = "input.button-1.login-button"
    btnLogout = "//a[text() = 'Log out']"


class AuthenticationPage:
    """Page object model for the authentication page."""

    def __init__(self, page):
        self.page = page

    def click_register(self):
        """Click the register navigation button from the site header."""
        self.page.locator(AuthenticationLocator.btnRegister).click()

    def click_login(self):
        """Click the login button from the site header."""
        self.page.locator(AuthenticationLocator.btnLogin).click()

    def select_gender(self, gender: str = "Male"):
        """Select the gender radio button."""
        locator = (
            AuthenticationLocator.rdGenderFemale
            if gender.strip().lower() == "female"
            else AuthenticationLocator.rdGenderMale
        )
        self.page.locator(locator).check()

    def fill_personal_details(self, first_name: str, last_name: str, email: str):
        """Fill first name, last name, and email."""
        self.page.locator(AuthenticationLocator.txtFirstName).fill(first_name)
        self.page.locator(AuthenticationLocator.txtLastName).fill(last_name)
        self.page.locator(AuthenticationLocator.txtEmail).fill(email)

    def fill_password(self, password: str, confirm_password: str):
        """Fill password and confirm password fields."""
        self.page.locator(AuthenticationLocator.txtPassword).fill(password)
        self.page.locator(AuthenticationLocator.txtConfirmPassword).fill(confirm_password)

    def submit_registration(self):
        """Submit the registration form."""
        self.page.locator(AuthenticationLocator.btnRegisterSubmit).click()

    def register_user(self, user_data: dict):
        """Fill the registration form from a dynamic user data dictionary."""
        self.select_gender(user_data.get("gender", "Male"))
        self.fill_personal_details(
            user_data["first_name"],
            user_data["last_name"],
            user_data["email"],
        )
        self.fill_password(user_data["password"], user_data["confirm_password"])
        self.submit_registration()

    def fill_login_details(self, email: str, password: str, remember_me: bool = False):
        """Fill login form fields."""
        self.page.locator(AuthenticationLocator.txtLoginEmail).fill(email)
        self.page.locator(AuthenticationLocator.txtLoginPassword).fill(password)
        if remember_me:
            self.page.locator(AuthenticationLocator.chkRememberMe).check()

    def submit_login(self):
        """Submit the login form."""
        self.page.locator(AuthenticationLocator.btnLoginSubmit).click()

    def login_user(self, login_data: dict):
        """Login using a dynamic login data dictionary."""
        self.fill_login_details(
            login_data["email"],
            login_data["password"],
            login_data.get("remember_me", False),
        )
        self.submit_login()
    