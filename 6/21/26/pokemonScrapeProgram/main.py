# [[ Dependencies ]]

import undetected_chromedriver as uc  # Dependencies
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from scrapeHelpers import (
    clickPokedexSite,
    showAdvancedSearch,
    clickFireT,
    submitButton,
    scrapeFirst10FireTypes,
)

GOOGLE_URL = "https://www.google.com"  # Declarations
QUERY = "pokemon pokedex site"
TARGET_URL_PART = "pokemon.com/us/pokedex"

options = uc.ChromeOptions()  # Init
driver = uc.Chrome(options=options, version_main=149)
wait = WebDriverWait(driver, 20)

#========================================================================================

try:
    print("Opening Google...")                              # Open Google
    driver.get(GOOGLE_URL)
    print("Making Google query")                            # Search Query
    search_box = wait.until(
        EC.presence_of_element_located((By.NAME, "q"))
    )
    search_box.send_keys(QUERY)
    search_box.send_keys(Keys.ENTER)
    print("Search submitted.")
    clickPokedexSite(driver, wait)                          # Click the pokedex site
    print("Loaded Pokedex site")
    showAdvancedSearch(wait)
    clickFireT(driver, wait)
    submitButton(driver, wait)
    print("Navigated pokedex. Scraping first 10 fire types")
    results = scrapeFirst10FireTypes(driver, wait)

finally:
    print("Program finished")  # Cleanup
    time.sleep(60) #keep browser open for 1 minute
    print("Closing browser.")