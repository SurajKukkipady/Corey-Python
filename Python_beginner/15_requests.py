import requests

r = requests.get("https://xkcd.com/353/")

print(r)
# print(dir(r))
# print(help(r))

#print(r.text)

r = requests.get("https://imgs.xkcd.com/comics/python.png")
with open('comic.png', 'wb') as f:
    f.write(r.content)

print(r.status_code)
print(r.ok)
print(r.headers)

print('########## Using httpbin #########')

payload = {'page': 2, 'count': 25}

r = requests.get("https://httpbin.org/get", params=payload)

print(r.text)
print(r.url)

print('########## Using post #########')

payload = {'user': 'suraj', 'password': 'password'}
r = requests.post("https://httpbin.org/post", data=payload)
print(r.text)
print(r.url)
print(r.json())

r_dict = r.json()
print(r_dict['form'])