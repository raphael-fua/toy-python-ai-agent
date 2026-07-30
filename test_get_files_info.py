from functions.get_files_info import get_files_info

def get_result(wd: str, td: str):
    if td == ".":
        print("Result for current directory:")
    else:
        print(f"Result for '{td}':")
    print(get_files_info(wd, td).replace("-", "  -"))

get_result("calculator", ".")
get_result("calculator", "pkg")
get_result("calculator", "/bin")
get_result("calculator", "../")





