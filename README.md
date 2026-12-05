
# Sophie AI

## The Digital Sanctuary

![Version](https://img.shields.io/badge/version-0.3.0-blue)
![Python](https://img.shields.io/badge/language-Python-blue)
![FastAPI](https://img.shields.io/badge/framework-FastAPI-green)
![Status](https://img.shields.io/badge/status-In%20Development-orange)

## Overview

Sophie AI is a personal artificial intelligence assistant
and the central coordinator of the AI Universe.

Sophie is designed to become a personalized digital
companion capable of assisting with everyday activities,
productivity, education, communication, automation,
and coordination with specialized AI assistants.

The project is developed through a structured,
story-driven programming course.

## Current Version

Version: 0.3.0

Development Stage: Lesson 3 - Conversation Engine

## Mission

Sophie's mission is to assist her creator, organize
information, improve productivity, and coordinate
the specialized assistants within the AI Universe.

## Current Features

- AI identity system
- Personality configuration
- Behavioral rules
- Emotional expression configuration
- Seven personality modes
- REST API
- Interactive API documentation
- Conversation management
- Automatic conversation titles
- Unique conversation identifiers
- Message history
- Short-term contextual memory
- Conversation statistics
- Conversation deletion
- Request validation
- Interactive terminal chat
- Error handling

## Technology Stack

- Python
- FastAPI
- Uvicorn
- Pydantic
- JSON
- Git
- GitHub
- Python Standard Library

## Project Structure

    Sophie/
    ├── app/
    │   ├── __init__.py
    │   ├── main.py
    │   └── core/
    │       ├── __init__.py
    │       ├── identity.py
    │       ├── personality.py
    │       ├── schemas.py
    │       └── conversation.py
    ├── config/
    │   ├── personality.json
    │   ├── behavior.json
    │   └── expressions.json
    ├── scripts/
    │   ├── __init__.py
    │   └── chat.py
    ├── .gitignore
    ├── README.md
    └── requirements.txt

## Installation

Open a terminal in the project directory.

Install the required dependencies:

    python -m pip install -r requirements.txt

## Starting the API Server

Run:

    python -m uvicorn app.main:app --reload

The development server will be available at:

http://127.0.0.1:8000

Interactive API documentation:

http://127.0.0.1:8000/docs

Alternative API documentation:

http://127.0.0.1:8000/redoc

## Starting the Terminal Chat

Keep the API server running.

Open a second terminal and execute:

    python -m scripts.chat

## Personality Modes

| Mode | Purpose |
| --- | --- |
| Companion | Friendly everyday conversation |
| Professional | Work and productivity |
| Teacher | Education and learning |
| Motivational | Encouragement and goal support |
| Focus | Concentration and task management |
| Emergency | Concise, urgent-style responses |
| Faith | Faith-oriented conversation |

Emergency mode is not a substitute for emergency
services or professional assistance.

## Terminal Commands

| Command | Description |
| --- | --- |
| /help | Display available commands |
| /new | Reset the active conversation |
| /id | Display the active conversation ID |
| /mode | Display the current personality mode |
| /mode teacher | Change to teacher mode |
| exit | Close the terminal application |

The /new command resets the terminal conversation
identifier without deleting the previous conversation
from server memory.

## API Endpoints

### System Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | / | Root endpoint |
| GET | /identity | Sophie identity |
| GET | /health | System health |
| GET | /version | Current version |
| GET | /mission | Sophie mission |

### Personality Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | /personality | Personality profile |
| GET | /personality/traits | Personality traits |
| GET | /personality/modes | Available modes |
| GET | /personality/rules | Behavioral rules |
| GET | /personality/backstory | Character backstory |
| GET | /personality/values | Core values |
| GET | /personality/interests | Personal interests |
| GET | /personality/expressions | Expression configuration |

### Conversation Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| POST | /chat | Send a message |
| GET | /conversations | List conversations |
| GET | /conversations/{conversation_id} | Retrieve conversation |
| GET | /conversations/{conversation_id}/history | Retrieve message history |
| DELETE | /conversations/{conversation_id} | Delete conversation |
| GET | /conversation-stats | Conversation statistics |

Total application API endpoints: 19

## Conversation Engine

The conversation engine manages communication
between the user and Sophie's personality system.

Each conversation contains:

- Unique conversation ID
- Automatic conversation title
- UTC creation timestamp
- Message history

Each message contains:

- Unique message ID
- Message role
- Message content
- UTC timestamp

Conversation titles are generated from the first
40 characters of the initial normalized message.

The contextual memory system retrieves up to six
recent messages.

## Supported Contextual Questions

Sophie currently recognizes:

- What did I just say?
- What was my last message?
- How many messages have we exchanged?
- What is our conversation ID?
- What was your last response?

These questions use rule-based contextual recognition.

## Example Chat Request

POST /chat

    {
        "message": "Hello Sophie",
        "mode": "teacher"
    }

To continue an existing conversation:

    {
        "message": "What did I just say?",
        "mode": "teacher",
        "conversation_id": "YOUR-CONVERSATION-ID"
    }

Replace YOUR-CONVERSATION-ID with the UUID
returned by the first request.

Expected contextual response:

    Your previous message was: Hello Sophie

## Conversation Statistics

GET /conversation-stats

Example:

    {
        "total_conversations": 1,
        "total_messages": 4,
        "user_messages": 2,
        "assistant_messages": 2
    }

## Error Handling

| HTTP Status | Description |
| --- | --- |
| 200 | Successful request |
| 400 | Whitespace-only message |
| 404 | Conversation not found |
| 422 | Invalid request data |

The API validates incoming messages and personality
modes before processing requests.

## Testing

Lesson 3 manual regression testing:

| Test Category | Passed |
| --- | --- |
| Existing API endpoints | 13/13 |
| Conversation API | 12/12 |
| Terminal application | 10/10 |
| Total | 35/35 |

The contextual memory system was repaired and
conversation API regression tests were repeated
successfully.

To check Python syntax:

    python -m compileall app scripts

## Current Limitations

- Conversations are stored in temporary memory.
- Restarting the server clears conversation history.
- Contextual recognition is rule-based.
- No large language model is connected yet.
- Persistent database storage is not implemented.
- User authentication is not implemented.
- External service integrations are not implemented.
- The development server is intended for local use.

## Security

Never commit:

- API keys
- Passwords
- Authentication tokens
- Private configuration
- Environment files containing secrets
- Sensitive personal information

Review Git changes before uploading to GitHub.

Do not expose the development API publicly
without appropriate authentication and security.

## Development Roadmap

### Completed Foundations

- Lesson 1: Project Foundation
- Lesson 2: Sophie's Identity
- Lesson 3: Conversation Engine implementation

### Upcoming Development

- Persistent SQLite database
- Long-term memory
- Personalized assistance
- Habit tracking
- Calendar integration
- Weather monitoring
- Travel and departure notifications
- Gmail integration
- Google Voice supported workflows
- Google Home integration
- Desktop application
- Mobile application
- Push notifications
- AI Universe coordination
- Security and maintenance systems

## Version History

### Version 0.3.0

- Conversation engine
- Conversation identifiers
- Message history
- Contextual memory
- Conversation statistics
- Automatic conversation titles
- Terminal chat commands
- Request validation
- Contextual memory repair
- Regression testing

### Version 0.2.0

- Personality engine
- Personality modes
- Behavioral rules
- Character expressions
- Identity expansion

### Version 0.1.0

- Initial project foundation
- FastAPI application
- Git repository
- Basic API endpoints

## Author

Clayton Batchelor

Creator and Developer of Sophie AI

## Project Status

Active Development

Sophie AI is part of the AI Universe project.

The Digital Sanctuary is only the beginning.