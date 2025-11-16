#%%
import requests
import json


url = 'http://127.0.0.1:5000/hook'
data = {"message": "run"}


r = requests.post(url, 
                  json = data)
                


#%%
with open('post-return.txt', 'w') as f:
    f.write(
        f'*****SEE THE RETURN MESSAGE FOR THE LAST POST BELOW*****\n{json.loads(r.text)}'
    )

