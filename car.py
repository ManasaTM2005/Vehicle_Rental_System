from vehicle import VEHICLE

class CAR(VEHICLE):
    def __init__(self,vehicle_number,brand,rental_price,seats):
        super().__init__(vehicle_number,brand,rental_price)
        self.seats=seats

    def car_details(self):
        self.vehicle_details()
        print(f"Number of seats:{self.seats}")

    def calculate_rent(self,days):
        return self.rental_price*days

obj_c=CAR("KA01AB1234","Toyota",1000,5)
obj_c.car_details()
print("Rental for 5 days:",obj_c.calculate_rent(5))