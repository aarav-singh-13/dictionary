import httpx

def meaning (word):

    url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}"

    try :
        response = httpx.get(url, timeout = 10.0)
        if(response.status_code != 200) : return None

        data = response.json()

        return data[0]["meanings"][0]["definitions"][0]["definition"]
    except httpx.HTTPError :
        print("check your internet connection")
        return None
