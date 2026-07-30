import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        awd = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(awd, directory))
        valid_target_dir = os.path.commonpath([awd, target_dir]) == awd
        if valid_target_dir is False:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if os.path.isdir(target_dir) is False:
            return f'Error: "{directory}" is not a directory'
        else:
            lines = ""
            for elt in os.scandir(target_dir):
                try:
                    name = elt.name
                    size = elt.stat().st_size
                    isdir = elt.is_dir()
                except:
                    return "Error:"
                lines += (
                    "- " 
                    + name 
                    + ": file_size=" 
                    + str(size) 
                    + " bytes, is_dir="
                    + str(isdir)
                    + "\n"
                )
            return lines
    except:
        return "Error:"

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}



