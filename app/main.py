from fastapi import FastAPI, status, HTTPException, Request
from app.services.get_users import get_all_user
from app.services.create_user import create_new_user
from app.services.update_user import update_user_by_id
from app.services.delete_user import delete_user_by_id
from app.services.user_validators import validate_email_unique
from app.config.db_connection import SessionDep
from fastapi.responses import JSONResponse
from app.config.constants import DEBUG, PROJECT_NAME
from fastapi.encoders import jsonable_encoder
from app.schemas.user import UserIn,UserOut, UserRes, UserUpdateIn, UserDeleteIn
from app.utils.responses import error_responses
from app.exceptions.validation import CustomeAPIException, custom_api_exception_handler
import traceback

app = FastAPI(
    debug=DEBUG, # False on production
    title=PROJECT_NAME,
    summary="This is a very simple crud application",
    description="This is very simple curd aplication",
    version="0.1.0",
    openapi_url="/simple_crud_openapi.json",
    docs_url="/docs",
    redoc_url="/redoc",
    default_response_class=JSONResponse
)


app.add_exception_handler(CustomeAPIException, custom_api_exception_handler) # add_exception_handler() method defined in starlette
     
@app.get("/get-users",response_model=UserRes,responses=error_responses(),name="get_user")
async def get_users(session: SessionDep):
    try:
        data = await get_all_user(session)
        responsedata = {
            "status_code":status.HTTP_200_OK,
            "message":"users list",
            "status":True,
            "data":data
        }
        encoded = jsonable_encoder(responsedata)
        response = JSONResponse(
            content=encoded,
            status_code=status.HTTP_200_OK
        )
        return response
    
    except CustomeAPIException as ce:
        raise ce
    except Exception as e:
        tb = traceback.extract_tb(e.__traceback__)
        http_status_code = status.HTTP_400_BAD_REQUEST
        data = {
            "status_code": http_status_code,
            "status":False,
            "message":f"{str(tb)}, Error: {str(e)}"
        }
        response = JSONResponse(content=data,status_code=http_status_code)
        return response

@app.post("/create-user", response_model=UserRes, name="create_user")
async def create_user(session: SessionDep, userdata:UserIn):
    try:
        await validate_email_unique(session, userdata)
        data = await create_new_user(session,userdata)
        responsedata = {
            "status_code":status.HTTP_200_OK,
            "message": "New user created",
            "status":True,
            "data":data
        }
        encoded = jsonable_encoder(responsedata)
        response = JSONResponse(
            content=encoded,
            status_code=status.HTTP_200_OK
        )
        return response
    except CustomeAPIException as ce:
        raise ce
    except Exception as e:
        tb = traceback.extract_tb(e.__traceback__)
        http_status_code = status.HTTP_400_BAD_REQUEST
        data = {
            "status_code": http_status_code,
            "status":False,
            "message":f"{str(tb)}, Error: {str(e)}"
        }
        response = JSONResponse(content=data,status_code=http_status_code)
        return response

@app.put("/update-user", response_model=UserRes, name="update_user")
async def update_user(session: SessionDep, userdata: UserUpdateIn):
    try:
        data = await update_user_by_id(session, userdata)
        responsedata = {
            "status_code":status.HTTP_200_OK,
            "message": "New user updated",
            "status":True,
            "data":data
        }
        encoded = jsonable_encoder(responsedata)
        response = JSONResponse(
            content=encoded,
            status_code=status.HTTP_200_OK
        )
        return response
    except CustomeAPIException as ce:
        raise ce
    except Exception as e:
        tb = traceback.extract_tb(e.__traceback__)
        http_status_code = status.HTTP_400_BAD_REQUEST
        data = {
            "status_code": http_status_code,
            "status":False,
            "message":f"{str(tb)}, Error: {str(e)}"
        }
        response = JSONResponse(content=data,status_code=http_status_code)
        return response


@app.delete("/delete-user", response_model=UserRes, name="delete_user")
async def delete_user(session: SessionDep, userdata: UserDeleteIn):
    try:
        data = await delete_user_by_id(session, userdata)
        responsedata = {
            "status_code":status.HTTP_200_OK,
            "message": "User deleted successfully",
            "status":True,
            "data": []
        }
        encoded = jsonable_encoder(responsedata)
        response = JSONResponse(
            content=encoded,
            status_code=status.HTTP_200_OK
        )
        return response

    except CustomeAPIException as ce:
        raise ce
    except Exception as e:
        tb = traceback.extract_tb(e.__traceback__)
        http_status_code = status.HTTP_400_BAD_REQUEST
        data = {
            "status_code": http_status_code,
            "status":False,
            "message":f"{str(tb)}, Error: {str(e)}"
        }
        response = JSONResponse(content=data,status_code=http_status_code)
        return response