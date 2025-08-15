import shutil
from pathlib import Path

from loguru import logger


def list_all_files_in_directory_with_given_extension(
    directory: str, extension: str
) -> list[Path]:
    """
    Lists all files in the specified directory.

    Args:
        directory (str): The path to the directory.

    Returns:
        list: A list of file names in the directory.
    """

    dir_path = Path(directory)
    if not dir_path.is_dir():
        raise ValueError(f"The path '{directory}' is not a valid directory.")

    return [f for f in dir_path.iterdir() if f.is_file() and f.name.endswith(extension)]


def copy_file_to_directory(file: Path, destination_directory: Path) -> None:
    """
    Copies a file to the specified directory.

    Args:
        file (Path): The path to the file to be copied.
        destination_directory (str): The path to the destination directory.

    """
    destination_path = Path.joinpath(destination_directory, file.name)

    shutil.copy2(file, destination_path)


def copy_files_with_extension_to_directory(
    source_directory: str, destination_directory: str, extension: str
) -> None:
    """
    Copies all files with a given extension from the source directory to the destination directory.

    Args:
        source_directory (str): The path to the source directory.
        destination_directory (str): The path to the destination directory.
        extension (str): The file extension to filter by.

    """
    source_path = Path(source_directory)
    destination_path = Path(destination_directory)

    if not source_path.is_dir():
        raise ValueError(f"The path '{source_directory}' is not a valid directory.")

    if not destination_path.is_dir():
        raise ValueError(
            f"The path '{destination_directory}' is not a valid directory."
        )

    files_to_copy = list_all_files_in_directory_with_given_extension(
        source_directory, extension
    )

    for file in files_to_copy:
        copy_file_to_directory(file, destination_path)
    logger.info(
        f"Copied {len(files_to_copy)} files with extension '{extension}' from '{source_directory}' to '{destination_directory}'."
    )
