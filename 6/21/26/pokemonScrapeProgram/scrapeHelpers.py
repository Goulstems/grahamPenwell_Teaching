from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


def clickPokedexSite(driver, wait):
	print("Looking for Pokedex link in Google results...")
	link = wait.until(
		EC.element_to_be_clickable(
			(By.XPATH, "//h3[contains(text(), 'Pok')]/ancestor::a[1]")
		)
	)
	print("Pokedex link found. Clicking...")
	link.click()
	print("Clicked. Waiting for Pokemon.com to load...")


def showAdvancedSearch(wait):
	print("Looking for 'Show Advanced Search' button...")
	btn = wait.until(
		EC.element_to_be_clickable(
			(By.XPATH, "//b[@class='text' and contains(text(), 'Show Advanced Search')]/..")
		)
	)
	print("Clicking 'Show Advanced Search'...")
	btn.click()
	print("Advanced Search panel opened.")


def clickFireT(driver, wait):
	print("Waiting for Fire filter row...")
	wait.until(
		EC.presence_of_element_located(
			(By.XPATH, "//span[contains(@class,'pill') and normalize-space()='Fire']")
		)
	)

	print("Looking for Fire 'T' toggle...")
	fire_t_toggle = wait.until(
		EC.element_to_be_clickable(
			(
				By.XPATH,
				"//span[contains(@class,'pill') and normalize-space()='Fire']/following-sibling::span[@data-type='type' and @data-value='fire'][1]"
			)
		)
	)

	try:
		fire_t_toggle.click()
	except Exception:
		# Fallback for cases where overlays intercept standard click.
		driver.execute_script("arguments[0].click();", fire_t_toggle)

	print("Clicked Fire 'T' toggle.")


def submitButton(driver, wait):
	print("Waiting for Search submit button...")
	submit_btn = wait.until(
		EC.element_to_be_clickable((By.ID, "search"))
	)

	print("Clicking Search submit button...")
	try:
		submit_btn.click()
	except Exception:
		# Fallback if a floating UI layer intercepts a normal click.
		driver.execute_script("arguments[0].click();", submit_btn)

	print("Search submitted on Pokedex page. Waiting for results...")
	print("Results loaded.")


def scrapeFirst10FireTypes(driver, wait):
	print("Scraping first 10 Pokemon cards from results...")

	wait.until(
		EC.presence_of_all_elements_located((By.CSS_SELECTOR, "#pokedex-results li, ul.results li"))
	)
	cards = driver.find_elements(By.CSS_SELECTOR, "#pokedex-results li, ul.results li")

	first_10 = cards[:10]
	results = []

	for idx, card in enumerate(first_10, start=1):
		try:
			number_text = card.find_element(By.CSS_SELECTOR, ".pokemon-info p").text.strip()
		except Exception:
			number_text = ""

		try:
			name_text = card.find_element(By.CSS_SELECTOR, ".pokemon-info h5").text.strip()
		except Exception:
			name_text = ""

		type_elems = card.find_elements(By.CSS_SELECTOR, ".abilities span")
		types = [t.text.strip() for t in type_elems if t.text.strip()]

		pokemon = {
			"index": idx,
			"number": number_text,
			"name": name_text,
			"types": types,
		}
		results.append(pokemon)
		print(f"{idx}. {number_text} | {name_text} | {', '.join(types)}")

	print(f"Scraped {len(results)} Pokemon entries.")
	return results
