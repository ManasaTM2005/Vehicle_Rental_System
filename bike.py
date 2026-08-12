from vehicle import VEHICLE

class BIKE(VEHICLE):
    def __init__(self,vehicle_number,brand,rental_price,engine_capacity):
        super().__init__(vehicle_number,brand,rental_price)
        self.engine_capacity=engine_capacity

    def bike_details(self):
        self.vehicle_details()
        print(f"Engine Capacity:{self.engine_capacity} cc")

    def calculate_rent(self, days):
        return self.rental_price*days

obj_b=BIKE("KA12CD5678","Honda",500,150)

obj_b.bike_details()

print("Rental for 6 days:",obj_b.calculate_rent(6))