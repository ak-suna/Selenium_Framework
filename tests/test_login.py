from pages.login_page import LoginPage

def test_successful_login(driver):
    login_page = LoginPage(driver)
    login_page.login("testingforcoddy14@gmail.com", "Testingcoddy@123")
    
    assert login_page.is_dashboard_displayed(), "Dashboard did not load after login."

def test_logout(driver):
    login_page = LoginPage(driver)
    login_page.login("testingforcoddy14@gmail.com", "Testingcoddy@123")
    login_page.logout()
    
    # Verify redirected back to login input
    assert login_page.is_element_visible(login_page.USERNAME_INPUT), "Logout failed."