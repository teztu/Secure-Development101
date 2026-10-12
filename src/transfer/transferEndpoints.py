# We will make fastaip router here for transfer

from fastapi import APIRouter, status, Depends, HTTPException
from utils.security import validate_jwt_user_token
from utils.constants import Endpoints
from utils.encryption import encrypt_note, decrypt_note
from src.transfer.transferSchema import TransferData, TransferResponse
from utils.db_model import User, Account, Transfer
from utils.db import get_db
from loggercfg import get_logger

from loggercfg import get_logger
logger= get_logger()

transfer_router = APIRouter(prefix=Endpoints.TRANSFER, tags=["transfer"])




@transfer_router.post("", #/post
                   status_code=status.HTTP_200_OK,
                   response_model=list[VoteCount]) #list instead of a single vote
def show_votes(db=Depends(get_db)):
    #no validaiton required
    votes = db.query(Votes).all()
    vote_counts = {} #create empty dict for cand:vote
    #count transfer in dict
    for vote in votes:
        candidate_id = vote.candidate_id
        vote_counts[candidate_id] = vote_counts.get(candidate_id, 0) + 1

    vote_results = []
    #save results in list
    for candidate_id, count in vote_counts.items():
        vote_results.append(VoteCount(
            candidate_id=candidate_id,
            votes=count)
        )

    logger.info("Votes list retrieved: %s", len(votes))
    return vote_results


