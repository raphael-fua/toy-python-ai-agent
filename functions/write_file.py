import os
def write_file(working_directory: str, file_path: str, content: str) -> str:

    try:

        absolute_working_directory = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(
            os.path.join(absolute_working_directory, file_path)
        )
        target_file_path_is_valid = (
                os.path.commonpath([absolute_working_directory, target_file_path]) 
                == absolute_working_directory
        )
        if not target_file_path_is_valid:
            return (
                f'Error: Cannot write to "{file_path}" as it is '
                'outside the permitted working directory'
            )
        if os.path.isdir(target_file_path):
            return (
                f'Error: Cannot write to "{file_path}" as it is a directory'
            )

        os.makedirs(os.path.dirname(target_file_path), exist_ok=True)

        with open(target_file_path, 'w') as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except:
        raise Exception(
                'Error: `os.path.method_placeholder(...)` or `open(...)` or'
                '`str.write` probably failed'
        )
        


schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "write or overwrite, in the file corresponding to `file_path`, the string passed to the `write_file` as `content`",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "a file path relative to the working directory",
                },
                "content": {
                    "type": "string",
                    "description": "the contents to be written to the given file",  
                }
            },
        },
    },
}


