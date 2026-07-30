import os
from config import MAX_CHARS

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        absolute_working_directory = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(absolute_working_directory,
                                                         file_path))
        target_file_path_is_valid = (
                os.path.commonpath([absolute_working_directory, target_file_path]) 
                == absolute_working_directory
        )
        if not target_file_path_is_valid:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file_path):
            return f'Error: File not found or is not a regular file:{file_path}'
        with open(target_file_path, "r") as f:
            file_content = f.read(MAX_CHARS)
            if f.read(1):
                file_content += (
                    f'[...File "{target_file_path}" truncated at {MAX_CHARS} characters]'
                )
            return file_content
    except:
        return (
            "Error: `os.path.abspath` or `os.path.normpath` or `os.path.join` or"
            "`os.path.commonpath` or `os.path.isfile` probably failed."
        )


schema_get_files_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "returns the contents of a file as a string, or as an error string",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "a file path relative to the working directory",
                },
            },
        },
    },
}






