
import json
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError

API_URL = "http://127.0.0.1:8000/chat"

def main():

    conversation_id = None

    print("============================")
    print("     SOPHIE AI v0.3.0")
    print("    The Digital Sanctuary")
    print("============================")

    print("Type exit to end the conversation.")

    while True:

        message = input("\nYou: ").strip()

        if message.lower() == "exit":
            print("Sophie: Goodbye, Creator!")
            break

        if not message:
            continue

        payload = {
            "message": message,
            "mode": "companion",
            "conversation_id": conversation_id
        }

        request = Request(
            API_URL,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Content-Type": "application/json"
            },
            method="POST"
        )

        try:

            with urlopen(request, timeout=10) as response:
                result = json.loads(
                    response.read().decode("utf-8")
                )

            conversation_id = result["conversation_id"]

            print(
                "Sophie: " + result["response"]
            )

        except HTTPError as error:
            print("API error:", error.code)

        except URLError:
            print("Unable to connect to Sophie.")
            print("Make sure the server is running.")

        except TimeoutError:
            print("The request timed out.")

if __name__ == "__main__":
    main()