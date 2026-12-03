import urllib.request

def check(url):
    try:
        r = urllib.request.urlopen(url,timeout=5)
        return{"url":url,"ok":True,"status":r.status}
    except Exception as error:
        return{"url":url,"ok":False,"error":str(error)}
