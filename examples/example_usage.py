import os
import sys

# Ensure we can import the SDK from the src directory for this example
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from jules_sdk.client import JulesClient
from jules_sdk.models import Session, SourceContext, GitHubRepoContext, AutomationMode

def main():
    api_key = os.environ.get("JULES_API_KEY")
    if not api_key:
        print("Please set the JULES_API_KEY environment variable.")
        return

    client = JulesClient(api_key=api_key)

    print("Listing sources...")
    try:
        sources, _ = client.list_sources()
        if not sources:
            print("No sources found.")
            return

        # Pick the first source for the demo
        source_to_use = sources[0]
        print(f"Using source: {source_to_use.name} ({source_to_use.githubRepo.owner}/{source_to_use.githubRepo.repo})")

        print("\nCreating a session...")
        new_session = Session(
            prompt="Check the README for spelling errors.",
            sourceContext=SourceContext(
                source=source_to_use.name,
                githubRepoContext=GitHubRepoContext(startingBranch="main")
            ),
            automationMode=AutomationMode.AUTOMATION_MODE_UNSPECIFIED,
            title="README Check"
        )

        created_session = client.create_session(new_session)
        print(f"Session created with ID: {created_session.name}")

        # In a real scenario, you might wait for the plan to be generated here by polling activities

        print("\nListing sessions...")
        sessions, _ = client.list_sessions(page_size=5)
        for s in sessions:
            print(f"- {s.title}: {s.name} ({s.state})")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
