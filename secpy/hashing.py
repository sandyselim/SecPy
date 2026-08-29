import hashlib

def calculate_hash(file_path, algorithm="sha256"):
    hash_function=hashlib.new(algorithm)

    with open(file_path,"rb") as file:
        while chunk := file.read(4096):
            hash_function.update(chunk)

    return hash_function.hexdigest()        