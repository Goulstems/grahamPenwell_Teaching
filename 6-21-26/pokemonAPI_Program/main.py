# [[ Dependencies ]]

import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


POKEAPI_BASE = "https://pokeapi.co/api/v2"
FIRE_TYPE_ENDPOINT = f"{POKEAPI_BASE}/type/fire"
POKEMON_ENDPOINT = f"{POKEAPI_BASE}/pokemon"
LIMIT = 10000000000000
DEFAULT_HEADERS = {
	"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36",
	"Accept": "application/json",
}

##==============================================================================
# [[ Helper functions ]]


def fetch_json(url):
	try:
		request = Request(url, headers=DEFAULT_HEADERS)
		with urlopen(request, timeout=20) as response:
			return json.loads(response.read().decode("utf-8"))
	except HTTPError as exc:
		raise RuntimeError(f"HTTP error {exc.code} for URL: {url}") from exc
	except URLError as exc:
		raise RuntimeError(f"Network error for URL: {url}") from exc


def get_fire_pokemon_names(limit):
	print("Fetching Fire-type Pokemon from PokeAPI...")
	type_data = fetch_json(FIRE_TYPE_ENDPOINT)
	pokemon_entries = type_data.get("pokemon", [])
	names = [entry["pokemon"]["name"] for entry in pokemon_entries]
	return names[:limit]


def get_pokemon_details(name):
	detail_url = f"{POKEMON_ENDPOINT}/{name}"
	detail_data = fetch_json(detail_url)

	pokemon_id = detail_data.get("id", "")
	types = [t["type"]["name"] for t in detail_data.get("types", [])]
	return {
		"id": pokemon_id,
		"name": name,
		"types": types,
	}

##==============================================================================

# [MAIN / DRIVER]

names = get_fire_pokemon_names(LIMIT)
print(f"Found {len(names)} Fire-type Pokemon. Fetching details...")

rows = []
for index, name in enumerate(names, start=1):
    details = get_pokemon_details(name)
    rows.append(details)
    print(f"{index}. #{details['id']} | {details['name']} | {', '.join(details['types'])}")