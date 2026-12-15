from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import Literal, Annotated
from model.predict import predict_output, model

app = FastAPI()

class UserInput(BaseModel):

    age: Annotated[int, Field(..., gt=0, lt=120, description='Age of the user')]
    sex: Annotated[Literal['female','male'], Field(..., description='Sex of the user')]
    bmi: Annotated[float, Field(..., description='BMI of the user')]
    children: Annotated[int, Field(..., lt=4, description='Children of the user')]
    smoker: Annotated[Literal['no','yes'], Field(..., description='Does user smoke?')]
    region: Annotated[str, Field(..., description='Region of the user')]

@app.get('/')
def home():
    return{'message': 'Medical Insurance Charges Prediction API'}

@app.get('/health')
def health_check():
    return{
        'status':'OK',
    }

@app.post('/predict')
def predict_premium(data: UserInput):

    user_input = {
        'age': data.age,
        'sex': data.sex,
        'bmi': data.bmi,
        'children': data.children,
        'smoker': data.smoker,
        'region': data.region
    }

    try:
        prediction = predict_output(user_input)

        return JSONResponse(status_code = 200, content={'predicted_category': prediction})

    except Exception as e:
        return JSONResponse(status_code=500, content=str(e))