
from datetime import datetime, timezone
from uuid import uuid4


class ConversationEngine:

    def __init__(self, personality_engine):
        self.personality_engine = personality_engine
        self.conversations = {}

    # ----------------------------------------
    # Timestamp Management
    # ----------------------------------------

    def get_timestamp(self):
        return datetime.now(timezone.utc).isoformat()

    # ----------------------------------------
    # Message Normalization
    # ----------------------------------------

    def normalize_message(self, message):
        return " ".join(message.split())

    # ----------------------------------------
    # Create Conversation
    # ----------------------------------------

    def create_conversation(self):
        conversation_id = str(uuid4())

        self.conversations[conversation_id] = {
            "id": conversation_id,
            "title": "New Conversation",
            "created_at": self.get_timestamp(),
            "messages": []
        }

        return conversation_id

    # ----------------------------------------
    # Retrieve Conversation
    # ----------------------------------------

    def get_conversation(self, conversation_id):
        if conversation_id not in self.conversations:
            raise KeyError(conversation_id)

        return self.conversations[conversation_id]

    # ----------------------------------------
    # Add Message
    # ----------------------------------------

    def add_message(self, conversation_id, role, content):
        conversation = self.get_conversation(conversation_id)

        message = {
            "id": str(uuid4()),
            "role": role,
            "content": content,
            "timestamp": self.get_timestamp()
        }

        conversation["messages"].append(message)

        return message

    # ----------------------------------------
    # Conversation History
    # ----------------------------------------

    def get_history(self, conversation_id):
        conversation = self.get_conversation(conversation_id)

        return conversation["messages"]

    # ----------------------------------------
    # Contextual Memory
    # ----------------------------------------

    def get_context(self, conversation_id, limit=6):
        history = self.get_history(conversation_id)

        return history[-limit:]

    # ----------------------------------------
    # List Conversations
    # ----------------------------------------

    def list_conversations(self):
        return [
            {
                "id": conversation["id"],
                "title": conversation["title"],
                "created_at": conversation["created_at"],
                "message_count": len(conversation["messages"])
            }
            for conversation in self.conversations.values()
        ]

    # ----------------------------------------
    # Conversation Statistics
    # ----------------------------------------

    def get_statistics(self):
        total_conversations = len(self.conversations)
        total_messages = 0
        user_messages = 0
        assistant_messages = 0

        for conversation in self.conversations.values():
            messages = conversation["messages"]

            total_messages += len(messages)

            for message in messages:

                if message["role"] == "user":
                    user_messages += 1

                elif message["role"] == "assistant":
                    assistant_messages += 1

        return {
            "total_conversations": total_conversations,
            "total_messages": total_messages,
            "user_messages": user_messages,
            "assistant_messages": assistant_messages
        }

    # ----------------------------------------
    # Delete Conversation
    # ----------------------------------------

    def delete_conversation(self, conversation_id):
        self.get_conversation(conversation_id)

        del self.conversations[conversation_id]

    # ----------------------------------------
    # Process Incoming Messages
    # ----------------------------------------

    def process_message(
        self,
        message,
        mode=None,
        conversation_id=None
    ):

        # Normalize the incoming message.

        normalized_message = self.normalize_message(message)

        # Reject empty messages.

        if not normalized_message:
            raise ValueError("Message cannot be empty")

        # Create a conversation if one does not exist.

        if conversation_id is None:
            conversation_id = self.create_conversation()

        # Retrieve the active conversation.

        conversation = self.get_conversation(conversation_id)

        # Generate an automatic conversation title.

        if not conversation["messages"]:
            conversation["title"] = normalized_message[:40]

        # Retrieve context BEFORE storing the current message.

        previous_context = self.get_context(conversation_id)

        # Generate Sophie's default personality response.

        result = self.personality_engine.respond(
            message=normalized_message,
            mode=mode
        )

        # Normalize the question for contextual recognition.

        question = (
            normalized_message
            .lower()
            .rstrip("?!.,")
            .strip()
        )

        # ------------------------------------
        # Recall Previous User Message
        # ------------------------------------

        if question in [
            "what did i just say",
            "what was my last message"
        ]:

            previous_user_messages = [
                item["content"]
                for item in previous_context
                if item["role"] == "user"
            ]

            if previous_user_messages:
                result["response"] = (
                    "Your previous message was: "
                    + previous_user_messages[-1]
                )

            else:
                result["response"] = (
                    "There is no previous user message."
                )

        # ------------------------------------
        # Count Conversation Messages
        # ------------------------------------

        elif question == "how many messages have we exchanged":

            message_count = len(
                self.get_history(conversation_id)
            )

            result["response"] = (
                f"We have exchanged {message_count} messages "
                "before your current question."
            )

        # ------------------------------------
        # Recall Conversation ID
        # ------------------------------------

        elif question == "what is our conversation id":

            result["response"] = (
                f"Our conversation ID is: {conversation_id}"
            )

        # ------------------------------------
        # Recall Previous Assistant Response
        # ------------------------------------

        elif question == "what was your last response":

            previous_assistant_messages = [
                item["content"]
                for item in previous_context
                if item["role"] == "assistant"
            ]

            if previous_assistant_messages:

                result["response"] = (
                    "My previous response was: "
                    + previous_assistant_messages[-1]
                )

            else:

                result["response"] = (
                    "I have not responded in this conversation yet."
                )

        # ------------------------------------
        # Store User Message
        # ------------------------------------

        self.add_message(
            conversation_id,
            "user",
            normalized_message
        )

        # ------------------------------------
        # Store Sophie Response
        # ------------------------------------

        self.add_message(
            conversation_id,
            "assistant",
            result["response"]
        )

        # ------------------------------------
        # Build Final API Response
        # ------------------------------------

        result["conversation_id"] = conversation_id

        result["context"] = self.get_context(
            conversation_id
        )

        result["message_count"] = len(
            self.get_history(conversation_id)
        )

        return result
