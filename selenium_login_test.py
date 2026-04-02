from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()

driver.get("https://www.youtube.com")

time.sleep(2)

driver.maximize_window()

search_box = driver.find_element(By.NAME, "search_query")
search_box.send_keys("open source software")

search_box.send_keys(Keys.RETURN)

time.sleep(5)

driver.quit()