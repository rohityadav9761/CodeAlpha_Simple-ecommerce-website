import requests

base_url = 'http://127.0.0.1:5000'

# Test homepage
response = requests.get(base_url + '/')
print(f"Homepage: {response.status_code}")

# Test product detail (assuming product id 1 exists)
response = requests.get(base_url + '/product/1')
print(f"Product Detail: {response.status_code}")

# Test register page
response = requests.get(base_url + '/register')
print(f"Register: {response.status_code}")

# Test login page
response = requests.get(base_url + '/login')
print(f"Login: {response.status_code}")

# Test cart (empty)
response = requests.get(base_url + '/cart')
print(f"Cart: {response.status_code}")

print("Testing completed.")
