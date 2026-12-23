from datetime import datetime


def generate_log(data):
    # STEP 1: only accept a list
    if type(data) != list:
        raise ValueError("Log data must be a list.")

    # STEP 2: make the filename
    today = datetime.now().strftime("%Y%m%d")
    filename = f"log_{today}.txt"

    # STEP 3: write each entry on its own line
    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    # STEP 4: tell the user, then hand back the filename
    print(f"Log written to {filename}")
    return filename


if __name__ == "__main__":
    log_data = ["User logged in", "User updated profile", "Report exported"]
    generate_log(log_data)