from PIL import Image
import spotipy
import spotify_connection as sc
import image_processor as im
import time

default_img = Image.open("prueba.png")

image, name, artist, album = sc.get_current(default_img)
image = im.process_image(image, size = (64, 64))
print(f"Now playing: ♫ {name} - {artist} ♫")
image.show()

while True:

    previous_im = image

    try:
        image, name, artist, album = sc.get_current(default_img)
    except spotipy.SpotifyException as e:
        if e.http_status == 429:
            espera = int(e.headers.get("Retry-After", 60)) + 1
            print("Se ha llegado al límite de la API, se procede a esperar {espera} segundos.")
            continue

    image = im.process_image(image, size = (64, 64))

    if image != previous_im:
        previous_im.close()
        image.show()
        print(f"Now playing: ♫ {name} - {artist} ♫") if name != "" else print("Nothing is playing")
        continue


    time.sleep(3)



