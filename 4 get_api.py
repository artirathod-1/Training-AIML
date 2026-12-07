import requests

r= requests.get("https://api.github.com/events")

print(r.status_code)
print(r.headers['content-type'])
print(r.encoding)
print(r.text)
print(r.json())

#query parameters
payload = {'key1': 'value1', 'key2': 'value2'}  
r=requests.get("https://httpbin.org/get", params=payload)
print(r.json())
#it is as good as sending a GET request to https://httpbin.org/get?key1=value1&key2=value2