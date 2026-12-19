from src.users.dtos import CreateUserDto,UserLoginDto
from sqlalchemy.orm import Session
from fastapi import HTTPException,status,Request,BackgroundTasks
from src.users.models import UserModel
from pwdlib import PasswordHash
import jwt
from jwt.exceptions import InvalidTokenError
from src.utils.settings import settings
from datetime import datetime,timedelta
from src.utils.mail import send_email


password_hash = PasswordHash.recommended()


def get_password_hash(password):
    return password_hash.hash(password)

def verify_password(plain_password,hashed_password):
    return password_hash.verify(plain_password,hashed_password)

async def register(body: CreateUserDto, bg_task:BackgroundTasks,db: Session):

    # validate username: Check Username Already Exists or not
    is_user = db.query(UserModel).filter(UserModel.username == body.username).first()
    if is_user:
        raise HTTPException(400, detail="Username Already Exist")

    # validate email: Check email address already exists or not
    is_user = db.query(UserModel).filter(UserModel.email == body.email).first()
    if is_user:
        raise HTTPException(400, detail="Email Address Already Exists")

    hash_password = get_password_hash(body.password)

    new_user = UserModel(
        name=body.name,
        username=body.username,
        hash_password=hash_password,
        email=body.email,
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    ## Send Email Confirmation
    # res = await send_email([new_user.email])
    # print(res)

    ## Send Email Confirmation
    bg_task.add_task(send_email,[new_user.email])
    return new_user


def login(body:UserLoginDto,db:Session):
    user = db.query(UserModel).filter(UserModel.username == body.username).first()

    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Your Entered Wrong Username..!")

    if not verify_password(body.password,user.hash_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Your Entered Wrong Password..!")


    exp_time = datetime.now() + timedelta(minutes=settings.EXP_TIME)    
    token = jwt.encode({"_id":user.id,"exp":exp_time.timestamp()},settings.SECRET_KEY,settings.ALGORITHM)


    return {
        "token": token
    }

def is_authenticated(request:Request,db:Session):
    try:
        token = request.headers.get("authorization")

        if not token:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="You are Unauthorized")

        token = token.split(" ")[-1]

        data = jwt.decode(token,settings.SECRET_KEY,settings.ALGORITHM)

        user_id = data.get("_id")

        # this code is not needed because jwt.decode raise exception if token is invalid
        
        # exp_time = data.get("exp")

        # current_time = datetime.now().timestamp()
        # if current_time > exp_time:
        #     raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="You are Unauthorized")

        user = db.query(UserModel).filter(UserModel.id == user_id).first()
        if not user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="You are Unauthorized")


        return user
    
    except InvalidTokenError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="You are Unauthorized")
        