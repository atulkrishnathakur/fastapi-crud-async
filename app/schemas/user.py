from pydantic import BaseModel, ConfigDict, Field, EmailStr, AfterValidator, BeforeValidator
from typing import Optional, Annotated
from fastapi import HTTPException, status
from app.exceptions.validation import CustomeAPIException

class Datacheck:
    @classmethod
    def check_name(cls, value: str) -> str:
        message = None
        if value == None or value=="":
            message = "Enter correct user name"
        elif isinstance(value, int):
            message = "Integer not supported",
        elif value.isnumeric():
            message = "Number not support in a name"
        if message is not None:
            raise CustomeAPIException(
                status_code=status.HTTP_400_BAD_REQUEST,
                status=False,
                message=message,
                data=[]
            )
        return value

    
    @classmethod
    def check_password(cls, value: str) -> str:
        message = None
        if value == None or value=="":
            message = "Password is required"
        elif(len(value) < 8):
            message = "Please enter strong password"
        if message:
            raise CustomeAPIException(
                status_code=status.HTTP_400_BAD_REQUEST,
                status=False,
                message=message,
                data=[]
            )
        return value
    
    @classmethod
    def check_email(cls, value):
        message = None
        if "@" not in value:
            message = "Plese enter valid email"
            
        if "." not in value:
            message = "Plese enter valid email"

        if message != None:      
            raise CustomeAPIException(
                status_code=status.HTTP_400_BAD_REQUEST,
                status=False,
                message=message,
                data=[]
            )
        return value


CheckName = Annotated[str, BeforeValidator(Datacheck.check_name), Field(examples=["Atul", "Krishna"])]
CheckPwd = Annotated[str, BeforeValidator(Datacheck.check_password), Field(examples=["123456789"])]
CheckEmail = Annotated[EmailStr, BeforeValidator(Datacheck.check_email), Field(examples=["atul@yopmail.com", "atul1@yopmail.com"])]

class UserIn(BaseModel):
    name: CheckName
    email: CheckEmail
    password: CheckPwd
    mobile: Optional[str] = Field(None, examples=["123456789"])

    # model_config = ConfigDict() # It use to set config and control for full model class

class UserOut(BaseModel):
    name: str
    email: str
    mobile: Optional[str] = None
    
    model_config = ConfigDict(from_attributes=True)

class UserRes(BaseModel):
    status_code: int
    message: str
    status: bool
    data: list[UserOut]

class UserUpdateIn(BaseModel):
    id: int = Field(..., examples=[5])
    name: CheckName
    email: str = Field(..., examples=["atul@yopmail.com", "atul1@yopmail.com"])
    mobile: Optional[str] = Field(None, examples=["123456789"])

class UserDeleteIn(BaseModel):
    id: int = Field(..., examples=[5])