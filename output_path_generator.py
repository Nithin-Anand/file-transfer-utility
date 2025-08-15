import datetime as dt
from pathlib import Path


def read_timestamp_metadata_from_newest_file(path_to_file: Path) -> dt.datetime:
    pass


def generate_output_top_level_path(
    file_date: dt.datetime, photos_root_folder: Path, folder_name: str
) -> Path:
    year = str(file_date.year)
    month = str(file_date.month).zfill(2)

    return Path(photos_root_folder, year, month, folder_name)
