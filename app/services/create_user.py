from app.db.models.users import User
from app.utils.hashing import Hash
from app.schemas.user import UserOut
from app.exceptions.validation import CustomeAPIException
from fastapi import status
import traceback

async def create_new_user(session, userdata):
    try:
        # usedata is object of pydantic class not a dictionary
        hashed_pwd = Hash.create_hash(userdata.password)
        user = User(
            name=userdata.name,
            email=userdata.email,
            password=hashed_pwd
        )
        session.add(user) # sync method, no await
        await session.commit()
        await session.refresh(user)
        newuser = UserOut.model_validate(user) # pydantic validate
        return newuser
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