import random
import time

def delay():

    time.sleep(random.uniform(3,7))


def scroll(page):

    pixels = random.randint(200,800)

    page.mouse.wheel(0,pixels)

    time.sleep(random.uniform(1,3))