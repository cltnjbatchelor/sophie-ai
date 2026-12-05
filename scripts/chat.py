
import json

from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError


API_URL = "http://127.0.0.1:8000/chat"

VALID_MODES = {
    "companion",
    "professional",
    "teacher",
    "motivational",
    "focus",
    "emergency",
    "faith"
}


def show_banner():

    print("============================")
    print("     SOPHIE AI v0.3.0")
    print("    The Digital Sanctuary")
    print("============================")
    print("Type /help for commands.")
    print("Type exit to end the session.")


def show_help():

    print("\nAvailable Commands:")
    print("---------------------------")
    print("/help - Show commands")
    print("/new  - Start a new conversation")
    print("/id   - Show conversation ID")
    print("/mode - Show current mode")
    print("/mode <name> - Change mode")
    print("exit  - Close Sophie")

    print("\nAvailable Modes:")

    for mode in sorted(VALID_MODES):
        print(f"  - {mode}")


def main():

    conversation_id = None
    current_mode = "companion"

    show_banner()

    while True:

        message = input(
            f"\nYou [{current_mode}]: "
        ).strip()

        command = message.lower()

        # Ignore empty input
        if not message:
            continue

        # Exit the application
        if command == "exit":

            print("Sophie: Goodbye, Creator!")
            break

        # Display help
        if command == "/help":

            show_help()
            continue

        # Start a new conversation
        if command == "/new":

            conversation_id = None

            print(
                "Sophie: Ready for a new conversation."
            )

            continue

        # Display conversation ID
        if command == "/id":

            if conversation_id is None:

                print(
                    "Sophie: No active conversation."
                )

            else:

                print(
                    f"Conversation ID: {conversation_id}"
                )

            continue

        # Display current mode
        if command == "/mode":

            print(
                f"Current mode: {current_mode}"
            )

            continue

        # Change personality mode
        if command.split()[0] == "/mode":

            requested_mode = command.split(
                maxsplit=1
            )[1]

            if requested_mode in VALID_MODES:

                current_mode = requested_mode

                print(
                    f"Sophie: Mode changed to "
                    f"{current_mode}."
                )

            else:

                print(
                    f"Invalid mode: {requested_mode}"
                )

                print(
                    "Type /help to see available modes."
                )

            continue

        # Reject unknown commands
        if command.startswith("/"):

            print(
                f"Unknown command: {message}"
            )

            print(
                "Type /help for available commands."
            )

            continue

        # Prepare the API request
        payload = {
            "message": message,
            "mode": current_mode,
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

            with urlopen(
                request,
                timeout=10
            ) as response:

                result = json.loads(
                    response.read().decode("utf-8")
                )

            conversation_id = result[
                "conversation_id"
            ]

            print(
                "Sophie: " + result["response"]
            )

        except HTTPError as error:

            print("API error:", error.code)

            if error.code == 404:

                print(
                    "Conversation may no longer exist."
                )

                print(
                    "Type /new to start again."
                )

        except TimeoutError:

            print("The request timed out.")

        except URLError:

            print(
                "Unable to connect to Sophie."
            )

            print(
                "Make sure the server is running."
            )


if __name__ == "__main__":

    main()
