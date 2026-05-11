# About this project
1. This is a very simple crud project with FastAPI framework
2. MySQL used for database
3. SQLAlchemy orm model used to execute mysql queries
4. python-decouple(https://pypi.org/project/python-decouple/) library used to get data from env file


# jsonable_encoder
1. jsonable_encoder is better than json.dict() 
2. jsonable_encoder converts python objects to json ready dict/list
3. jsonable_encoder makes datetime, UUID, Enum, Pydantic models, sets, frozensets to JSON‑friendly


# password hashing
1. Reference: https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/#hash-and-verify-the-passwords 
1. install the `pip install "pwdlib[argon2]"` for password hashing
```
(venv) atulkrishnathakur@atul-pc:~/fastapi_projects/fastapi-crud-sqlalchemy-model$ pip install "pwdlib[argon2]"
```


# How to send Aditional response
1. Reference: https://fastapi.tiangolo.com/advanced/additional-responses/#additional-response-with-model 
2. You can declare additional responses, with additional status codes, media types, descriptions, etc.



# pydatic validateion
1. pydantic used to validate data
2. We are checking duplicate email from database in pydatic for validation
3. We have created a custom exception class to raise exception as per required response formate


# Async SQLAlchemy
1. Reference: https://docs.sqlalchemy.org/en/21/orm/extensions/asyncio.html 
2. install `aiomysql` driver for `mysql` database
```
pip install aiomysql
```
3. install `asyncpg` driver for `postgresql` database
```
pip install asyncpg
```
4. install `aiosqlite` driver for `sqlite` database

# Exception
1. A custom exception created and handle the exception