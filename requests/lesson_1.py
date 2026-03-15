import requests

pet_create = requests.post(
    url='https://petstore.swagger.io/v2/pet',
    json={
        "id": 10066,
          "category": {
            "id": 100,
            "name": "Charley"
          },
          "name": "doggie",
          "photoUrls": [
            "null"
          ],
          "tags": [
            {
              "id": 1001,
              "name": "dog"
            }
          ],
          "status": "available"
    }
)
pet_id = pet_create.json()["id"]





pet_update = requests.put(
    url=f'https://petstore.swagger.io/v2/pet',
    json={"id": pet_id,
          "category": {
            "id": 100,
            "name": "Charley_Test"
          },
          "name": "doggie",
          "photoUrls": [
            "null"
          ],
          "tags": [
            {
              "id": 1001,
              "name": "dog"
            }
          ],
          "status": "available"}
)





pet_info = requests.get(
    url=f'https://petstore.swagger.io/v2/pet/{pet_id}',
    headers={}
)
print(pet_info.status_code)
print(pet_info.json())





pet_delete = requests.delete(
    url=f'https://petstore.swagger.io/v2/pet/{pet_id}'
)
assert pet_delete.status_code == 200