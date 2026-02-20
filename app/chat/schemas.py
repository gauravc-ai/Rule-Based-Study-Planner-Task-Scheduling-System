from pydantic import BaseModel


class ChatReq(BaseModel):
    user_id : int
    user_name : str
    message : str