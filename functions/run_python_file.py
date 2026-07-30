import os
import subprocess
def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:

    try:

        absolute_working_directory = os.path.abspath(working_directory)

        target_file_path = os.path.normpath(
            os.path.join(absolute_working_directory, file_path)
        )
        
        is_allowed = (
                os.path.commonpath([absolute_working_directory, target_file_path]) 
                == absolute_working_directory
        )

        if not is_allowed:
            return (
                f'Error: Cannot execute "{file_path}" as it is '
                'outside the permitted working directory'
            )

        if not os.path.isfile(target_file_path):
            return (f'Error: "{file_path}" does not exist or is not a regular file')

        if not file_path[-3:] == ".py":
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file_path]
        if args is not None:
            command.extend(args)
        completed_process = subprocess.run(
            args=command,
            capture_output=True,
            cwd=absolute_working_directory,
            text=True,
        )

        output_string = ""
        if completed_process.returncode != 0:
            output_string += f"Process exited with code {completed_process.returncode}\n"
        if completed_process.stderr is None and completed_process.stdout is None:
            output_string += "No output produced"
        else:
            if completed_process.stdout is not None:
                output_string += "STDOUT:" + completed_process.stdout
            if completed_process.stderr is not None:
                output_string += "STDERR:" + completed_process.stderr

        return output_string

    except:
        raise Exception(f"Error: executing Python file: {file_path}"
        )


schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "run python code corresponding to `file_path`, which was passed to `run_python_file` as an argument and returns a string that describes if the run was successful",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "the file path, relative to the working directory, that `run_python_file` must execute",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "linux style optional argument (eg --verbose)",
                }
            },
        },
    },
}





