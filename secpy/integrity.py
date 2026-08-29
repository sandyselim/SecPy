import json
from pathlib import Path
from hashing import calculate_hash

def create_baseline(file_paths, output_file):
    baseline={}

    for file_path in file_paths:
        path= Path(file_path)

        if path.exists() and path.is_file():
            baseline[str(path)]= calculate_hash(path)


    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(
            baseline,
            file,
            indent=4
        )       


def check_integrity(baseline_file):
    with open(baseline_file,
              "r," 
              (encoding= "utf-8")
              ) as file: 
        baseline=json.load(file)
    results={}
    for file_path, original_hash in baseline.items():
        path=Path(file_path)

        if not path.exists():
            results[file_path]= "MISSING"
            continue

        current_hash=calculate_hash(path)

        if current_hash == original_hash:
            results[file_path]= "UNCHANGED"

        else:
            results[file_path]= "MODIFIED"    


    return results


def validate_file(file_path):
    path=Path(file_path)

    if not path.exists():
        raise FileNotFoundError(
            "File does not exist."
        )

    if not path.is_file():
        raise ValueError(
            "Path is not a file."
        )
    return path