import unittest
from unittest.mock import MagicMock, patch
from jules_sdk.client import JulesClient
from jules_sdk.models import Session, SourceContext, GitHubRepoContext, Source, GitHubRepo

class TestJulesClient(unittest.TestCase):
    def setUp(self):
        self.client = JulesClient(api_key="test_key")

    @patch('requests.Session.get')
    def test_list_sources(self, mock_get):
        mock_response = MagicMock()
        mock_response.json.return_value = {
            "sources": [
                {
                    "name": "sources/github/owner/repo",
                    "id": "github/owner/repo",
                    "githubRepo": {"owner": "owner", "repo": "repo"}
                }
            ],
            "nextPageToken": "next_token"
        }
        mock_response.status_code = 200
        mock_get.return_value = mock_response

        sources, next_token = self.client.list_sources()
        self.assertEqual(len(sources), 1)
        self.assertIsInstance(sources[0], Source)
        self.assertEqual(sources[0].name, "sources/github/owner/repo")
        self.assertEqual(next_token, "next_token")

    @patch('requests.Session.post')
    def test_create_session(self, mock_post):
        mock_response = MagicMock()
        mock_response.json.return_value = {
            "name": "sessions/123",
            "prompt": "test prompt",
            "sourceContext": {
                "source": "sources/github/owner/repo",
                "githubRepoContext": {"startingBranch": "main"}
            }
        }
        mock_response.status_code = 200
        mock_post.return_value = mock_response

        session = Session(
            prompt="test prompt",
            sourceContext=SourceContext(
                source="sources/github/owner/repo",
                githubRepoContext=GitHubRepoContext(startingBranch="main")
            )
        )
        created_session = self.client.create_session(session)
        self.assertEqual(created_session.name, "sessions/123")

    @patch('requests.Session.post')
    def test_send_message(self, mock_post):
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_post.return_value = mock_response

        self.client.send_message("sessions/123", "hello")
        mock_post.assert_called_with(
            "https://jules.googleapis.com/v1alpha/sessions/123:sendMessage",
            json={"prompt": "hello"}
        )

if __name__ == '__main__':
    unittest.main()
