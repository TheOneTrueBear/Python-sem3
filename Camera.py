from picamzero import Camera
from time import sleep
import requests

licenseApi = 'https://api.platerecognizer.com/v1/plate-reader/'
CarApi = 'https://sem3-backend-ghgzb0d0cec4hwfx.norwayeast-01.azurewebsites.net/api/Car'


image_counter = 1

cam = Camera()
regions = ['dk']

cam.take_photo(f"../Pictures/carImage{image_counter}.jpg")

sleep(0.5)

with open(f"../Pictures/carImage{image_counter}.jpg", "rb") as image_file:
    response = requests.post(licenseApi,
                files=dict(upload=image_file),
                data=dict(regions=regions),
                headers={'Authorization': 'Token 93a25c2c1a4d325b63d2286021faf7daf7eb385f'}
    )

print(response.json())
response.raise_for_status()

results = response.json().get('results')
if results is None or len(results) == 0:
    print("No license plate detected.")
else:
    for result in results:
        if result.get('score') > 0.8:
            plate_number = result.get('plate')
            print(f"Detected license plate: {plate_number}")
            CarApiResponse = requests.post(CarApi, json=plate_number, timeout=10)
            print("Car API status:", CarApiResponse.status_code)
            print("Car API response:", CarApiResponse.text)
            print(CarApiResponse.raise_for_status())
            break
    else:
        print("No license plate detected.")

