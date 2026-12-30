import json, urllib.request

TOK = open("/root/.cf_token").read().strip()
ACCT = "932655c262ad50bd3105563788d2c5ea"
NS = "ca82138580e4451b8cb0487873e0db8c"
BASE = f"https://api.cloudflare.com/client/v4/accounts/{ACCT}/storage/kv/namespaces/{NS}"

def req(method, url, data=None, ctype=None):
    r = urllib.request.Request(url, data=data, method=method)
    r.add_header("Authorization", "Bearer " + TOK)
    if ctype:
        r.add_header("content-type", ctype)
    with urllib.request.urlopen(r, timeout=30) as resp:
        return resp.status, resp.read().decode()[:300]

st, body = req("GET", BASE + "/keys")
keys = [k["name"] for k in json.loads(body)["result"]] if st == 200 else []
print("keys:", keys)
for k in keys:
    if k.startswith("wl:") or k == "count":
        try:
            print(k[:12], req("DELETE", BASE + "/values/" + urllib.parse.quote(k, safe=""))[0])
        except Exception as e:
            print(k[:12], "err", e)
print("put count=0", req("PUT", BASE + "/values/count", b"0", "text/plain")[0])
print("left:", req("GET", BASE + "/keys")[1])
