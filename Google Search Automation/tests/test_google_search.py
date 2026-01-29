from selenium.webdriver.common.by import By

def test_google_search(driver):
    search_box = driver.find_element(By.NAME, "q")
    search_box.send_keys("Selenium Python")
    search_box.submit()

    assert "Selenium" in driver.title

