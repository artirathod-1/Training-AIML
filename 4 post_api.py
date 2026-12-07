import requests
r = requests.post("https://httpbin.org/post", data = {'harry': 'value'})
print(r.text)

#other request types
r= requests.put("https://httpbin.org/put", data = {'a': '1', 'b': '2'})
print(r.text)

r= requests.delete("https://httpbin.org/delete")
print(r.text)