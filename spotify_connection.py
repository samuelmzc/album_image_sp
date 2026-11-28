import os
from io import BytesIO

import requests
import spotipy
from PIL import Image
from spotipy.oauth2 import SpotifyOAuth

def get_current(
        default = None
):
    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=os.environ["SPOTIPY_CLIENT_ID"],
    client_secret=os.environ["SPOTIPY_CLIENT_SECRET"],
    redirect_uri="http://127.0.0.1:8888/callback",
    scope="user-read-currently-playing",
    cache_path="./.env/.spotify_cache",       # guarda el token para no pedir login cada vez
    ))

    actual = sp.currently_playing()
    if not actual or not actual.get("item"):
        return (default, "", "", "")

    item = actual["item"]
    imagenes = item.get("album", {}).get("images") or item.get("images", [])   # 2ª opción: podcasts
    if not imagenes:
        return (default, "", "", "")

    url = imagenes[2]["url"]               # la primera es la más grande (640x640)
    resp = requests.get(url, timeout=10)
    resp.raise_for_status()

    name = item["name"]
    artist = item["artists"]
    album_all = item["album"]


    image = Image.open(BytesIO(resp.content))   # abre la imagen

    return (image, name, artist[0]["name"], album_all)