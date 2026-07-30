import os
import argparse
import json
from dotenv import load_dotenv
from openai import OpenAI

from prompts import system_prompt
from functions.call_function import available_functions, call_function
from functions.get_files_info import get_files_info


def main():
    print("Hello from build-an-ai-agent-in-python!")
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key is None:
        raise Exception("`api_keys` could not be set and so is `None`")


    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    #We can now access `args.user_prompt` and `args.--verbose`

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]

    for _ in range(20):  # max 20 iterations to preserve tokens

        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=available_functions,
        )
        if response.usage is None:
            raise RuntimeError("response is assigned None")

        message = response.choices[0].message
        messages.append(message)
            # We need to ensure that, in each iteration of the loop,
            # the model is aware of everything IT has said so far.

        if message.tool_calls is not None and len(message.tool_calls) != 0:
            for tool_call in message.tool_calls:
                function_args = json.loads(tool_call.function.arguments or "{}")
                print(f"Calling function: {tool_call.function.name}({function_args})")
                result_message = call_function(tool_call, args.verbose)
                messages.append(result_message)
                    # Model also needs to see RESULTS of function calls it requested.
                if args.verbose:
                    print(f"User prompt: {args.user_prompt}")
                    print("Prompt tokens: ", response.usage.prompt_tokens)
                    print("Response tokens: ", response.usage.completion_tokens)
                    print(f"-> {result_message['content']}")
        else:
            print("Final response:")
            print(message.content)
            break

if __name__ == "__main__":
    main()










