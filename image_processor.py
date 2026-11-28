import torch
import torchvision as tv
import PIL
from PIL import Image
import numpy as np

def process_image(
        image: Image,
        size: tuple,
        method: Image.Resampling = Image.Resampling.LANCZOS 
) -> Image:
    """
    Procesa la imagen y la reescala al tamaño deseado.

    :param image: Imagen a procesar
    :type image: PIL.Image
    :param size: Tamaño de la imagen de salida
    :type size: tuple
    :param method: Método de reescalado
    :type method: PIL.Image.Resampling
    :return Procesada: Imagen Procesada
    :type Procesada: PIL.Image
    """
    image = image.resize(size, method)
    return image