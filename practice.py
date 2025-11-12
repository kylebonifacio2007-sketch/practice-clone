# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from webdriver_manager.chrome import ChromeDriverManager

# driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
# driver.get("https://www.google.com")
# print("Opened Google successfully!")
# driver.quit()

from selenium import webdriver
from selenium.webdriver.ie.service import Service


service = Service(r"C:\MyFiles\IEWebDriver\IEDriverServer_x64_4.14.0\IEDriverServer.exe")
driver = webdriver.Ie(service=service)

driver.set_page_load_timeout(10)
driver.get("https://www.google.com")
print("Opened Google successfully!")
driver.quit()