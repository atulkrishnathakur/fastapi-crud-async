from app.db.models.users import User
from sqlalchemy import select
from app.exceptions.validation import CustomeAPIException
from fastapi import status
import traceback

async def validate_email_unique(session, userdata):
    try:
        stmt = select(User).where(User.email == userdata.email)
        result = await session.execute(stmt)
        users = result.scalars().first()
        if hasattr(users,'email'):
            message="Duplicate email found"
            raise CustomeAPIException(
                status_code=status.HTTP_400_BAD_REQUEST,
                status=False,
                message=message,
                data=[]
            )
        else:
            return True
    except CustomeAPIException as ce:
        raise ce
    except Exception as e:
        tb = traceback.extract_tb(e.__traceback__)
        raise CustomeAPIException(
            status_code=status.HTTP_400_BAD_REQUEST,
            status=False,
            message=f"{str(tb)}, Error: {str(e)}",
            data=[]
        )