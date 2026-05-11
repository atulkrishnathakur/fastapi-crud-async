from app.db.models.users import User
from sqlalchemy import select
from app.exceptions.validation import CustomeAPIException
from fastapi import status
import traceback

async def delete_user_by_id(session, userdata):
    try:
        stmt = select(User).where(User.id == userdata.id)
        result = await session.execute(stmt)
        dbuser = result.scalars().first()
        await session.delete(dbuser)
        await session.commit()
        return "user deleted"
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