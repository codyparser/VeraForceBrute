import platform
import json
import sys
from pathlib import Path
from typing import Final

import subprocess
import os

from itertools import combinations, chain


def get_powerset(numbers_list):
    all_combinations = chain.from_iterable(combinations(numbers_list, r) for r in range(len(numbers_list) + 1))
    return list(all_combinations)


def unmount_veracrypt(vc_executable=None, drive_letter=None, force=False):
    # Arguments for unmounting:
    # /u: Unmount specific letter (e.g. 'X'). If omitted, unmounts ALL volumes.
    # /f: Forces unmount even if files are in use by other apps.
    # /q /s: Runs in the background without popups.
    args = [vc_executable]

    if drive_letter:
        args.extend(["/u", drive_letter])
    else:
        args.append("/u")  # Unmounts all if no letter provided

    if force:
        args.append("/f")

    args.extend(["/q", "/s"])

    try:
        subprocess.run(args, check=True)
        target = drive_letter if drive_letter else "All volumes"
        print(f"Successfully unmounted: {target}")
    except subprocess.CalledProcessError:
        print("Unmount failed. The drive might be in use.")


def mount_advanced_veracrypt(vc_executable, volume_path, drive_letter, password):
    if not os.path.exists(vc_executable):
        print("VeraCrypt not found.")
        return

    # Updated Arguments:
    # /hash: Specifies the PRF algorithm (SHA512)
    # /m ro: Mounts as read-only
    # /e: Opens an Explorer window after mounting
    # /a: Auto-mounts the volume
    args = [
        vc_executable,
        "/v", volume_path,
        "/l", drive_letter,
        "/p", password,
        "/hash", "sha512",
        "/m", "ro",
        "/e",
        "/a",
        "/q", "/s"  # Quit and Silent for background execution
    ]

    try:
        subprocess.run(args, check=True)
        print(f"Successfully mounted {volume_path} as Read-Only on {drive_letter}: with the password {password}")
        unmount_veracrypt(vc_executable=vc_executable, force=True)
        SystemExit(0)
    except subprocess.CalledProcessError as e:
        print(f"Unable to mount {volume_path}, failed with exit code: {e.returncode} for password {password}")


def extract_config(config) -> str:
    default_config: Final = config["default"]
    if "user_defined" not in config:
        return default_config

    user_defined = config["user_defined"]
    mount_point = user_defined["mount_point"]
    veracrypt_executable = user_defined["veracrypt_executable"]
    base_password = user_defined["base_password"]
    trial_combinations = user_defined["trial_combinations"]

    if not any([mount_point.strip(), veracrypt_executable.strip(), base_password.strip()]):
        return default_config

    if not trial_combinations:
        return default_config

    return user_defined


if __name__ == "__main__":
    this_system = ""
    if platform.system() == "Windows":
        this_system = "windows"
    elif platform.system() == "Linux":
        this_system = "linux"
    elif platform.system() == "Darwin":
        this_system = "mac"
    else:
        print(f"Python is running on an unknown OS: {platform.system()}")

    current_script_file = Path(__file__).resolve()
    current_script_dir = current_script_file.parent
    config_file = current_script_dir / 'config' / f"{this_system}.config.json"
    config = None
    try:
        with config_file.open('r') as f:
            config = extract_config(json.load(f))
    except FileNotFoundError:
        print(f"Error: The file '{config_file.name}' was not found in the script directory.")

    mount_point = config["mount_point"]
    veracrypt_executable = config["veracrypt_executable"]
    base_password = config["base_password"]
    trial_combinations = config["trial_combinations"]

    all_combinations = get_powerset(trial_combinations)
    encryped_file = sys.argv[:][1]
    if not os.path.exists(encryped_file):
        print(f"Encrypted file {encryped_file} not found.")
        SystemExit(1)

    for a_combination in all_combinations[:]:
        length_of_set = len(a_combination)
        permutation = ""
        if length_of_set > 0:
            permutation = permutation.join(a_combination)

        password = f"{base_password}{permutation}"
        mount_advanced_veracrypt(vc_executable=veracrypt_executable,
                                 volume_path=fr"{encryped_file}",
                                 drive_letter=mount_point,
                                 password=password)
