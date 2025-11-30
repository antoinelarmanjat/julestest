import requests
from typing import List, Optional, Tuple, Any, Dict
from .models import Session, Source, Activity

class JulesClient:
    def __init__(self, api_key: str, base_url: str = "https://jules.googleapis.com/v1alpha"):
        self.api_key = api_key
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()
        self.session.headers.update({
            "X-Goog-Api-Key": self.api_key,
            "Content-Type": "application/json"
        })

    def _get_url(self, path: str) -> str:
        return f"{self.base_url}/{path.lstrip('/')}"

    def list_sources(self, page_size: Optional[int] = None, page_token: Optional[str] = None) -> Tuple[List[Source], Optional[str]]:
        url = self._get_url("sources")
        params = {}
        if page_size:
            params['pageSize'] = page_size
        if page_token:
            params['pageToken'] = page_token

        response = self.session.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        sources = [Source.from_dict(item) for item in data.get("sources", [])]
        next_page_token = data.get("nextPageToken")
        return sources, next_page_token

    def get_source(self, name: str) -> Source:
        url = self._get_url(name)
        response = self.session.get(url)
        response.raise_for_status()
        return Source.from_dict(response.json())

    def create_session(self, session: Session) -> Session:
        url = self._get_url("sessions")
        response = self.session.post(url, json=session.to_dict())
        response.raise_for_status()
        return Session.from_dict(response.json())

    def get_session(self, name: str) -> Session:
        url = self._get_url(name)
        response = self.session.get(url)
        response.raise_for_status()
        return Session.from_dict(response.json())

    def list_sessions(self, page_size: Optional[int] = None, page_token: Optional[str] = None) -> Tuple[List[Session], Optional[str]]:
        url = self._get_url("sessions")
        params = {}
        if page_size:
            params['pageSize'] = page_size
        if page_token:
            params['pageToken'] = page_token

        response = self.session.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        sessions = [Session.from_dict(item) for item in data.get("sessions", [])]
        next_page_token = data.get("nextPageToken")
        return sessions, next_page_token

    def approve_plan(self, session_name: str) -> None:
        url = self._get_url(f"{session_name}:approvePlan")
        response = self.session.post(url)
        response.raise_for_status()

    def send_message(self, session_name: str, prompt: str) -> None:
        url = self._get_url(f"{session_name}:sendMessage")
        payload = {"prompt": prompt}
        response = self.session.post(url, json=payload)
        response.raise_for_status()

    def list_activities(self, session_name: str, page_size: Optional[int] = None, page_token: Optional[str] = None) -> Tuple[List[Activity], Optional[str]]:
        url = self._get_url(f"{session_name}/activities")
        params = {}
        if page_size:
            params['pageSize'] = page_size
        if page_token:
            params['pageToken'] = page_token

        response = self.session.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        activities = [Activity.from_dict(item) for item in data.get("activities", [])]
        next_page_token = data.get("nextPageToken")
        return activities, next_page_token

    def get_activity(self, activity_name: str) -> Activity:
        url = self._get_url(activity_name)
        response = self.session.get(url)
        response.raise_for_status()
        return Activity.from_dict(response.json())
