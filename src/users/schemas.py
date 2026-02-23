from pydantic import BaseModel, Field

class UserSchema(BaseModel):
    name: str = Field(description="Name of the User")
    username: str = Field(description="UserName of the User")
    password: str = Field(description="Password of the User")
    email: str = Field(description="Email of the User")

class UserSchemaResponse(BaseModel):
    name: str = Field(description="Name of the User")
    username: str = Field(description="UserName of the User")
    email: str = Field(description="Email of the User")

class LoginSchema(BaseModel):
    username: str = Field(description="UserName of the User")
    password: str = Field(description="Password of the User")