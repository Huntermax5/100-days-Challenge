import requests

class DataManager:
    def __init__(self):
        self.sheety_endpoint = "" #Place your sheety endpoint here
        self.destinations = {}
        
    def get_destination_data(self):
        response = requests.get(url=self.sheety_endpoint)
        price_data = response.json()["prices"]
        self.destinations = price_data
        return self.destinations
    
    def update_destination_codes(self):
        for city in self.destinations:
            new_data = {
                "price": {
                    "iataCode": city["iataCode"]
                }
            }
            response = requests.put(
                url=f"{self.sheety_endpoint}/{city['id']}",
                json=new_data
            )
            print(response.text)