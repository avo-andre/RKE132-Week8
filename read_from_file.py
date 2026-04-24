from utils import clean_my_list
import random

def read_data(file_path):

    with open(file_path, "r", encoding="utf-8") as file:
        data = clean_my_list(file.readlines())
        random_item = random.choice(data)
        return random_item


        

