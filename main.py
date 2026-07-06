from Utils.file_handler import read_file, write_file
from Services.AI_service import summarize_text


try:

    text = read_file(
        "Data/input.txt"
    )


    summary = summarize_text(
        text
    )


    write_file(
        "Data/summary.txt",
        summary
    )


    print("Summary created successfully")


except Exception as e:

    print("Something went wrong")

    print(e)