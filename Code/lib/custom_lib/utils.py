import os
import numpy as np
from . import fixed_point_handler

def read_file(file_name):
    lines = []
    with open(file_name, 'r') as file:
        for line in file:
            lines.append(line.strip())
            
    return lines

def read_complex_number_file(file_name):
    lines = []
    with open(file_name, 'r') as file:
        for line in file:
            lines.append(complex(line.strip()))

    return lines

def write_file(file_name, lines):
    with open(file_name, 'w') as file:
        for line in lines:
            file.write(str(line) + '\n')

def create_folder(saved_folder):
    try:
        os.mkdir(saved_folder)
        print(f"Directory '{saved_folder}' created successfully.")
    except FileExistsError:
        print(f"Directory '{saved_folder}' already exists.")
    except PermissionError:
        print(f"Permission denied: Unable to create '{saved_folder}'.")
    except Exception as e:
        print(f"An error occurred: {e}")