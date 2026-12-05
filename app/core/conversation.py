from datetime import datetime, timezone
from uuid import uuid4


class ConversationEngine:

    def __init__(self, personality_engine):
        self.personality_engine = personality_engine
        self.conversations = {}

    def get_timestamp(self):
        return datetime.now(timezone.utc).isoformat()

    def normalize_message(self, message):
        return " ".join(message.split())

    def create_conversation(self):
        conversation_id = str(uuid4())

        self.conversations[conversation_id] = {
            "id": conversation_id,
            "title": "New Conversation",
            "created_at": self.get_timestamp(),
            "messages": [],
        }

        return conversation_id

    def get_conversation(self, conversation_id):
        if conversation_id not in self.conversations:
            raise KeyError(conversation_id)

        return self.conversations[conversation_id]

    def add_message(self, conversation_id, role, content):
        conversation = self.get_conversation(conversation_id)

        message = {
            "id": str(uuid4()),
            "role": role,
            "content": content,
            "timestamp": self.get_timestamp(),
        }

        conversation["messages"].append(message)

        return message

    def get_history(self, conversation_id):
        conversation = self.get_conversation(conversation_id)

        return conversation["messages"]

    def get_context(self, conversation_id, limit=6):
        history = self.get_history(conversation_id)

        return history[-limit:]


    def list_conversations(self):
        return [
            {
                "id": conversation["id"],
                "title": conversation["title"],
                "created_at": conversation["created_at"],
                "message_count": len(conversation["messages"]),
            }
            for conversation in self.conversations.values()
        ]
        
    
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


    def delete_conversation(self, conversation_id):

        self.get_conversation(conversation_id)

        del self.conversations[conversation_id]

    def process_message(self, message, mode=None, conversation_id=None):
        normalized_message = self.normalize_message(message)

        if not normalized_message:
            raise ValueError("Message cannot be empty.")

        if conversation_id is None:
            conversation_id = self.create_conversation()

        conversation = self.get_conversation(conversation_id)

        if not conversation["messages"]:
            conversation["title"] = normalized_message[:40]

        previous_context = self.get_context(conversation_id)

        result = self.personality_engine.respond(message=normalized_message, mode=mode)

        if normalized_message.lower().rstrip("?!.,") in [
            "what did i just say",
            "what was my last message",
        ]:
            preveious_user_message = [
                item["content"] for item in previous_context if item["role"] == "user"
            ]

            if preveious_user_message:
                result["response"] = (
                    "Your previous message was: " + preveious_user_message[-1]
                )
            else:
                result["response"] = "There is no previous user message."

        self.add_message(conversation_id, "user", normalized_message)

        self.add_message(conversation_id, "assistant", result["response"])

        result["conversation_id"] = conversation_id

        result["context"] = self.get_context(conversation_id)
        result["message_count"] = len(self.get_history(conversation_id))

        return result
