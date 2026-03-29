import os
import argparse
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

from config import MODEL_NAME
from functions.call_function import available_functions, call_function
from prompts import SYSTEM_PROMPT


load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)


def main():
    if api_key is None:
        raise RuntimeError("no api key")
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    for _ in range(20):
        content = client.models.generate_content(
            model=MODEL_NAME,
            contents=messages,
            config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT, tools=[available_functions]),
        )

        if content.usage_metadata is None:
            raise RuntimeError("no usage metadata")

        if content.candidates is not None:
            for candidate in content.candidates:
                messages.append(candidate)

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {content.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {content.usage_metadata.candidates_token_count}")

        func_results = []

        if content.function_calls is not None:
            for func_call in content.function_calls:
                function_call_result = call_function(func_call, verbose=args.verbose)

                if (
                    not function_call_result.parts
                    or not function_call_result.parts[0].function_response
                    or not function_call_result.parts[0].function_response.response
                ):
                    raise Exception(f"Error: bad function call: {func_call.name}{func_call.args}")

                func_results.append(function_call_result.parts[0])

                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")

            messages.append(types.Content(role="user", parts=func_results))
        else:
            print(f"Response:\n{content.text}")
            break

    if content.function_calls is not None:
        print("Error: model has not finished her task")
        sys.exit(1)


if __name__ == "__main__":
    main()
