from dataclasses import dataclass, field
from typing import Optional, List, Any, Dict, Union
from enum import Enum
import json

class AutomationMode(str, Enum):
    AUTOMATION_MODE_UNSPECIFIED = "AUTOMATION_MODE_UNSPECIFIED"
    AUTO_CREATE_PR = "AUTO_CREATE_PR"

class State(str, Enum):
    STATE_UNSPECIFIED = "STATE_UNSPECIFIED"
    QUEUED = "QUEUED"
    PLANNING = "PLANNING"
    AWAITING_PLAN_APPROVAL = "AWAITING_PLAN_APPROVAL"
    AWAITING_USER_FEEDBACK = "AWAITING_USER_FEEDBACK"
    IN_PROGRESS = "IN_PROGRESS"
    PAUSED = "PAUSED"
    FAILED = "FAILED"
    COMPLETED = "COMPLETED"

def safe_enum(enum_cls, value):
    try:
        return enum_cls(value)
    except ValueError:
        return value

@dataclass
class BaseModel:
    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        if data is None:
            return None
        return cls(**data)

    def to_dict(self):
        result = {}
        for k, v in self.__dict__.items():
            if v is None:
                continue
            if hasattr(v, 'to_dict'):
                result[k] = v.to_dict()
            elif isinstance(v, list):
                result[k] = [i.to_dict() if hasattr(i, 'to_dict') else i for i in v]
            elif isinstance(v, Enum):
                result[k] = v.value
            else:
                result[k] = v
        return result

@dataclass
class GitHubRepo(BaseModel):
    owner: str
    repo: str

    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        if data is None: return None
        return cls(
            owner=data.get("owner"),
            repo=data.get("repo")
        )

@dataclass
class Source(BaseModel):
    name: str
    id: str
    githubRepo: GitHubRepo

    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        if data is None: return None
        return cls(
            name=data.get("name"),
            id=data.get("id"),
            githubRepo=GitHubRepo.from_dict(data.get("githubRepo"))
        )

@dataclass
class GitHubRepoContext(BaseModel):
    startingBranch: str

    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        if data is None: return None
        return cls(startingBranch=data.get("startingBranch"))

@dataclass
class SourceContext(BaseModel):
    source: str
    githubRepoContext: Optional[GitHubRepoContext] = None

    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        if data is None: return None
        return cls(
            source=data.get("source"),
            githubRepoContext=GitHubRepoContext.from_dict(data.get("githubRepoContext")) if data.get("githubRepoContext") else None
        )

@dataclass
class PullRequest(BaseModel):
    url: str
    title: str
    description: str

    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        if data is None: return None
        return cls(
            url=data.get("url"),
            title=data.get("title"),
            description=data.get("description")
        )

@dataclass
class SessionOutput(BaseModel):
    pullRequest: Optional[PullRequest] = None

    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        if data is None: return None
        return cls(
            pullRequest=PullRequest.from_dict(data.get("pullRequest")) if data.get("pullRequest") else None
        )

@dataclass
class Session(BaseModel):
    prompt: str
    sourceContext: SourceContext
    name: Optional[str] = None
    id: Optional[str] = None
    title: Optional[str] = None
    requirePlanApproval: Optional[bool] = None
    automationMode: Optional[Union[AutomationMode, str]] = None
    createTime: Optional[str] = None
    updateTime: Optional[str] = None
    state: Optional[Union[State, str]] = None
    url: Optional[str] = None
    outputs: Optional[List[SessionOutput]] = None

    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        if data is None: return None
        return cls(
            prompt=data.get("prompt"),
            sourceContext=SourceContext.from_dict(data.get("sourceContext")) if data.get("sourceContext") else None,
            name=data.get("name"),
            id=data.get("id"),
            title=data.get("title"),
            requirePlanApproval=data.get("requirePlanApproval"),
            automationMode=safe_enum(AutomationMode, data.get("automationMode")) if data.get("automationMode") else None,
            createTime=data.get("createTime"),
            updateTime=data.get("updateTime"),
            state=safe_enum(State, data.get("state")) if data.get("state") else None,
            url=data.get("url"),
            outputs=[SessionOutput.from_dict(o) for o in data.get("outputs")] if data.get("outputs") else None
        )

@dataclass
class PlanStep(BaseModel):
    id: str
    title: str
    index: Optional[int] = None

    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        if data is None: return None
        return cls(
            id=data.get("id"),
            title=data.get("title"),
            index=data.get("index")
        )

@dataclass
class Plan(BaseModel):
    id: str
    steps: List[PlanStep]

    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        if data is None: return None
        return cls(
            id=data.get("id"),
            steps=[PlanStep.from_dict(s) for s in data.get("steps", [])]
        )

@dataclass
class PlanGenerated(BaseModel):
    plan: Plan

    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        if data is None: return None
        return cls(
            plan=Plan.from_dict(data.get("plan"))
        )

@dataclass
class PlanApproved(BaseModel):
    planId: str

    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        if data is None: return None
        return cls(planId=data.get("planId"))

@dataclass
class ProgressUpdated(BaseModel):
    title: str
    description: Optional[str] = None

    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        if data is None: return None
        return cls(
            title=data.get("title"),
            description=data.get("description")
        )

@dataclass
class BashOutput(BaseModel):
    output: str
    command: Optional[str] = None
    exitCode: Optional[int] = None

    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        if data is None: return None
        return cls(
            output=data.get("output"),
            command=data.get("command"),
            exitCode=data.get("exitCode")
        )

@dataclass
class GitPatch(BaseModel):
    baseCommitId: Optional[str] = None
    unidiffPatch: Optional[str] = None
    suggestedCommitMessage: Optional[str] = None

    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        if data is None: return None
        return cls(
            baseCommitId=data.get("baseCommitId"),
            unidiffPatch=data.get("unidiffPatch"),
            suggestedCommitMessage=data.get("suggestedCommitMessage")
        )

@dataclass
class ChangeSet(BaseModel):
    source: str
    gitPatch: GitPatch

    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        if data is None: return None
        return cls(
            source=data.get("source"),
            gitPatch=GitPatch.from_dict(data.get("gitPatch"))
        )

@dataclass
class Media(BaseModel):
    data: str
    mimeType: str

    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        if data is None: return None
        return cls(
            data=data.get("data"),
            mimeType=data.get("mimeType")
        )

@dataclass
class Artifact(BaseModel):
    bashOutput: Optional[BashOutput] = None
    changeSet: Optional[ChangeSet] = None
    media: Optional[Media] = None

    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        if data is None: return None
        return cls(
            bashOutput=BashOutput.from_dict(data.get("bashOutput")) if data.get("bashOutput") else None,
            changeSet=ChangeSet.from_dict(data.get("changeSet")) if data.get("changeSet") else None,
            media=Media.from_dict(data.get("media")) if data.get("media") else None
        )

@dataclass
class Activity(BaseModel):
    name: str
    id: str
    createTime: str
    originator: str
    planGenerated: Optional[PlanGenerated] = None
    planApproved: Optional[PlanApproved] = None
    progressUpdated: Optional[ProgressUpdated] = None
    sessionCompleted: Optional[Dict[str, Any]] = None
    artifacts: Optional[List[Artifact]] = None

    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        if data is None: return None
        return cls(
            name=data.get("name"),
            id=data.get("id"),
            createTime=data.get("createTime"),
            originator=data.get("originator"),
            planGenerated=PlanGenerated.from_dict(data.get("planGenerated")) if data.get("planGenerated") else None,
            planApproved=PlanApproved.from_dict(data.get("planApproved")) if data.get("planApproved") else None,
            progressUpdated=ProgressUpdated.from_dict(data.get("progressUpdated")) if data.get("progressUpdated") else None,
            sessionCompleted=data.get("sessionCompleted"),
            artifacts=[Artifact.from_dict(a) for a in data.get("artifacts")] if data.get("artifacts") else None
        )
