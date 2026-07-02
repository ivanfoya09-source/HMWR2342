import time
import requests
from concurrent.futures import ThreadPoolExecutor

BASE_URL = "https://jsonplaceholder.typicode.com"


def fetch(url):
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception:
        return None


def get_user_dashboard(user_id: int):
    start = time.perf_counter()

    urls = {
        "profile": f"{BASE_URL}/users/{user_id}",
        "posts": f"{BASE_URL}/users/{user_id}/posts",
        "albums": f"{BASE_URL}/users/{user_id}/albums",
        "photos": f"{BASE_URL}/photos?userId={user_id}&_limit=10",
    }

    with ThreadPoolExecutor(max_workers=4) as executor:
        futures = {
            key: executor.submit(fetch, url)
            for key, url in urls.items()
        }

    profile = futures["profile"].result()
    posts = futures["posts"].result()
    albums = futures["albums"].result()
    photos = futures["photos"].result()

    end = time.perf_counter()

    return {
        "profile": profile,
        "posts": posts,
        "albums": albums,
        "photos": photos,
        "statistics": {
            "posts_count": len(posts) if posts else 0,
            "albums_count": len(albums) if albums else 0,
            "photos_count": len(photos) if photos else 0,
        },
        "execution_time": f"{end-start:.4f} sec"
    }