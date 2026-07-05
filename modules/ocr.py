import easyocr
import numpy as np


reader = easyocr.Reader(
    ['en', 'hi'],
    gpu=True
)


def extract_text(image):

    # PIL Image -> numpy array

    img_array = np.array(image)


    result = reader.readtext(
        img_array,
        detail=0
    )


    text = " ".join(result)


    return text