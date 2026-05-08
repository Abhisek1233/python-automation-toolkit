import requests
import json


class APIFetcher:
    def fetch_users(self):
        try:
            url = "https://jsonplaceholder.typicode.com/users"

            response = requests.get(url)

            if response.status_code == 200:
                data = response.json()

                with open("output/api_users.json", "w") as file:
                    json.dump(data, file, indent=4)

                print("API data fetched successfully!")

            else:
                print("Failed to fetch API data")

        except Exception as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    fetcher = APIFetcher()
    fetcher.fetch_users()