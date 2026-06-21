import requests

# ====================== Get Movie by ID ======================
def get_movieinfo_id(movie_id):

    url = f'https://moviesapi.ir/api/v1/movies/{movie_id}'
    
    response = requests.get(url)
    
    if response.status_code != 200:
        return 'ERROR'
    else:
        response = response.json()
        title = response['title']
        year = response['year']
        country = response['country']
        imdb_rate = response['imdb_rating']
        return title, year, country, imdb_rate


# ====================== Get Movie by Name ======================
def get_movieinfo_byName(movie_name):
    url = f'https://moviesapi.ir/api/v1/movies'

    parameters = {
        'q': movie_name
    }
    
    response = requests.get(url, params=parameters)
    
    if response.status_code != 200:
        return 'ERROR'
    else:
        response = response.json()
        response = response['data'][0]
        title = response['title']
        year = response['year']
        country = response['country']
        imdb_rate = response['imdb_rating']
        return title, year, country, imdb_rate

if __name__ == "__main__":
    result = get_movieinfo_byName("batman")
    if result == "Error":
        print("NOt")
    else:
        print(result)


