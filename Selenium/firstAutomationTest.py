from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import time

# service = Service("/Users/jayanagaprakashthota/Prakash/Projects/chromedriver-mac-arm64/chromedriver")
# driver = webdriver.Chrome(service=service)

# driver.get("https://www.linkedin.com/jobs/")

# driver = webdriver.Chrome()
# driver.get("https://www.google.com")
# input("Press Enter to exit...") 

# from selenium import webdriver
import time
from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://www.linkedin.com/feed/")

driver1 = webdriver.Chrome()
driver1.get("https://gmail.com")
time.sleep(5)
print("Opened Google in Chrome!")
print("Page title is:", driver.title)
driver1.quit()
time.sleep(2)  # keeps browser open for 15 seconds

driver.maximize_window()
time.sleep(2)  # keeps browser open for 5 seconds
print(driver.title)
driver.refresh()
time.sleep(2)  # keeps browser open for 5 seconds
driver.get("https://google.com")
time.sleep(2)
driver.back()
time.sleep(2)
driver.forward()
time.sleep(2)
print(driver.current_url)
print(driver.page_source)





