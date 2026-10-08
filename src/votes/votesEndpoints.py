# We will make fastaip router here for votes

from fastapi import APIRouter, status, Depends, HTTPException
from utils.constants import Endpoints
from src.user.userSchema import UserVoteData, UserVoteResponse
from utils.db_model import User, Votes
from utils.db import get_db

from loggercfg import get_logger
logger= get_logger()

user_router = APIRouter(prefix=Endpoints.VOTES, tags=["votes"])




@user_router.get(Endpoints.VOTES,
                   status_code=status.HTTP_200_OK,
                   response_model=list[UserVoteResponse]) #list instead of a single vote
def show_votes(db=Depends(get_db)):
    #no validaiton required
    votes = db.query(Votes).all()
    vote_counts = {} #create empty dict for cand:vote

    for vote in votes:
        candidate_id = vote.candidate_id
        vote_counts[candidate_id] = vote_counts.get(candidate_id, 0) + 1


    logger.info("Votes list retrieved: %s", len(votes))
    return vote_counts