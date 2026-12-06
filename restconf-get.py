import json
import requests
requests.packages.urllib3.disable_warnings()

api_url = "https://10.10.10.5/restconf/data/ietf-interfaces:interfaces"
headers = {
  "Accept": "application/yang-data+json",
  "Content-type": "application/yang-data+json",
}

basicauth = ("admin", "admin")

resp = requests.get(api_url, auth=basicauth, headers=headers, verify=False)
print(resp) 
print(json.dumps(resp.json(), indent=2))
