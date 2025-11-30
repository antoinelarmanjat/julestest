# Jules Python SDK

This is the Python SDK for the Jules API, allowing you to programmatically access Jules's capabilities to automate and enhance your software development lifecycle.

## Installation

You can install the SDK using pip (assuming you are installing from the local source for now):

```bash
pip install .
```

## Authentication

To use the Jules API, you need an API key. You can generate one in the Jules web app settings.

## Usage

### Initialization

```python
from jules_sdk.client import JulesClient

client = JulesClient(api_key="YOUR_API_KEY")
```

### Sources

List available sources:

```python
sources, next_page_token = client.list_sources()
for source in sources:
    print(f"Name: {source.name}, ID: {source.id}")
```

Get a specific source:

```python
source = client.get_source("sources/github/owner/repo")
```

### Sessions

Create a new session:

```python
from jules_sdk.models import Session, SourceContext, GitHubRepoContext, AutomationMode

session = Session(
    prompt="Create a boba app!",
    sourceContext=SourceContext(
        source="sources/github/owner/repo",
        githubRepoContext=GitHubRepoContext(startingBranch="main")
    ),
    automationMode=AutomationMode.AUTO_CREATE_PR,
    title="Boba App"
)

created_session = client.create_session(session)
print(f"Session created: {created_session.name}")
```

Get a session:

```python
session = client.get_session("sessions/SESSION_ID")
```

List sessions:

```python
sessions, next_page_token = client.list_sessions(page_size=10)
for session in sessions:
    print(f"Session: {session.title} ({session.name})")
```

Approve a plan:

```python
client.approve_plan("sessions/SESSION_ID")
```

Send a message:

```python
client.send_message("sessions/SESSION_ID", "Can you add more boba?")
```

### Activities

List activities for a session:

```python
activities, next_page_token = client.list_activities("sessions/SESSION_ID")
for activity in activities:
    print(f"Activity: {activity.id}, Type: {activity.originator}")
    if activity.planGenerated:
        print("Plan generated!")
```

## Development

To run tests:

```bash
python3 -m unittest discover tests
```
