"""Day 4 — auth schemas. Fill the TODOs."""
# from pydantic import BaseModel, ConfigDict
#
# class UserRegister(BaseModel):        # Q2 input
#     username: str
#     password: str
#
# class UserRead(BaseModel):            # output — NO password field ever
#     id: int
#     username: str
#     role: str
#     model_config = ConfigDict(from_attributes=True)
#
# class Token(BaseModel):               # Q3 output
#     access_token: str
#     token_type: str = "bearer"
