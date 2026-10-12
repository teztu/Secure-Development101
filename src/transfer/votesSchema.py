from pydantic import BaseModel

class VoteCount(BaseModel):
    candidate_id: int
    votes: int