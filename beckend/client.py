import requests

# data = requests.post('http://127.0.0.1:5000/hello_world/', json={'j_1': 'v_1'}, params={'k1': 'v1'},
#                      headers={'token': 'rtyghukhjpo'})
#
# print(data.status_code)
# print(data.text)
data = requests.get('http://127.0.0.1:5000/users')
print(data.status_code)
print(data.text)

# #ata = requests.post('http://127.0.0.1:5000/add')
# url = 'http://127.0.0.1:5000/add'
# my_data = {
#     'name': 'ivan_petrov',
#     'e_mail': 'ivan@ivan'
# }
#
# response = requests.post(url, json=my_data)
#
# print(response.status_code) # Выведет код ответа, например 200
# print(response.json())      # Выведет о