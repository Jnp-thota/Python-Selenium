# from selenium import webdriver
# import time


# driver = webdriver.Chrome()
# driver.get("https://www.linkedin.com/feed/")

# time.sleep(2)
# driver.execute_script("window.open('http://gmail.com', '_blank');")

# time.sleep(5)



# windows=driver.window_handles

# windows.switch_to.window(windows[0])
# print(driver.title)

# time.sleep(2)

# windows.switch_to.window(windows[2])
# print(driver.title)

# time.sleep(2)
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class HiddenElements:

    def testExpedia(self):
        driver = webdriver.Chrome()
        driver.maximize_window()
        driver.get("https://www.expedia.com/")

        wait = WebDriverWait(driver, 20)
        
        time.sleep(5)

        # Click Flights tab
        flights_tab = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//span[text()='Flights']"))
        )
        flights_tab.click()
        time.sleep(5)

        # Wait for main flight form container
        wait.until(
            EC.presence_of_element_located((By.ID, "wizard-flight-pwa"))
        )
        time.sleep(5)

        # Locate "Leaving from" input by aria-label
        leaving_from = wait.until(
            EC.presence_of_element_located((By.XPATH, "//input[@aria-label='Leaving from']"))
        )
        leaving_from.click()
        time.sleep(5)
        leaving_from.send_keys("New York")
        time.sleep(5)

        # Wait for suggestions and select first
        first_suggestion = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//ul[contains(@class,'autocomplete')]//li[1]")
            )
        )
        first_suggestion.click()

        print("Leaving from field filled successfully!")

        driver.quit()


HiddenEle = HiddenElements()
HiddenEle.testExpedia()
