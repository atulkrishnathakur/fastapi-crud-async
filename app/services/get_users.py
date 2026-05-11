from app.db.models.users import User
from sqlalchemy import select
from app.schemas.user import UserOut
from app.exceptions.validation import CustomeAPIException
from fastapi import status
import traceback

async def get_all_user(session):
    try:
        stmt = select(User)
        result = await session.execute(stmt)
        users = result.scalars().all()
        return [UserOut.model_validate(user) for user in users] # vaidate user data from pydantic before return
    except Exception as e:
        tb = traceback.extract_tb(e.__traceback__)
        raise CustomeAPIException(
            status_code=status.HTTP_400_BAD_REQUEST,
            status=False,
            message=f"{str(tb)}, Error: {str(e)}",
            data=[]
        )