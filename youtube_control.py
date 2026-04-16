import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = None

def open_youtube():
    global driver
    driver = webdriver.Chrome()
    driver.get("https://www.youtube.com")

def search_video(query):
    global driver

    if driver is None:
        open_youtube()

    wait = WebDriverWait(driver, 10)

    try:
        # 🔥 search box wait + click
        search_box = wait.until(
            EC.element_to_be_clickable((By.NAME, "search_query"))
        )

        search_box.clear()
        search_box.send_keys(query)
        search_box.send_keys(Keys.RETURN)

        # 🔥 wait for results
        time.sleep(2)

        # 🔥 better selector (important)
        videos = wait.until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, "a#video-title"))
        )

        # 🔥 first visible video click
        for video in videos:
            if video.is_displayed():
                video.click()
                break

    except Exception as e:
        print("FULL ERROR:", e)

def next_video():
    global driver
    if driver is not None:
        body = driver.find_element(By.TAG_NAME, "body")
        body.send_keys(Keys.SHIFT, 'n')

def previous_video():
    global driver
    if driver is not None:
        body = driver.find_element(By.TAG_NAME, "body")
        body.send_keys(Keys.SHIFT, 'p')

def focus_player():
    global driver
    if driver is not None:
        driver.execute_script("document.body.click();")