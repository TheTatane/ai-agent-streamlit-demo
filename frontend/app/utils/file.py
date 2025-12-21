import os


def save_file(files: list):
    """
    Saves each file in the provided list to a specified directory.

    This function iterates over each file in the provided list and saves it to the directory
    'app/files/' with the original file name. If 'app/files' does not exist, it will be created
    The file content is written in binary mode.

    Parameters:
    - files (list): A list of file objects to be saved. Each file object should have a 'name' attribute
      and a 'getbuffer' method that returns the file content as bytes.

    Returns:
    None
    """
    os.makedirs("app/files", exist_ok=True)
    for i in files:
        with open(f"app/files/{i.name}", "wb") as f:
            f.write(i.getbuffer())


def check_image_upload(list):
    """
    Checks if an image list is provided and processes it.

    This function checks if the provided list is not None.
    - If it is not None, it prints the list,
    saves a file from the list using the `save_file` function, and returns the first element of the list.
    - If the list is None, it returns None.

    Parameters:
    - list: A list of files to be processed. Can be None.

    Returns:
    - The first element of the list if the list is not None, otherwise None.
    """
    if list is not None:
        print(list)
        save_file(list)
        return list[0]
    else:
        return None
