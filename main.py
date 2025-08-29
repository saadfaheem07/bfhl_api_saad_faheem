from fastapi import FastAPI,Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import List,Any
import re
from datetime import datetime

app=FastAPI()

full_name="saad_faheem_khan_pattan"
dob="01072003"
email="saad.faheem2022@vitstudent.ac.in"
roll_number="22BPS1216"

user_id=f"{full_name}_{dob}"

_int_re=re.compile(r"^[+-]?\d+$")
_alpha_re=re.compile(r"^[A-Za-z]+$")

class InputModel(BaseModel):
    data: List[Any]

def is_int_str(s:str) -> bool:
    return bool(_int_re.match(s))

def is_alpha_str(s:str) -> bool:
    return bool(_alpha_re.match(s))

def to_upper_alphas(items:List[str]) -> List[str]:
    out = []
    for x in items:
        if is_alpha_str(x):
            out.append(x.upper())
    return out

def reverse_alternating_caps(all_inputs:List[str]) -> str:
    letters=[]
    for token in all_inputs:
        for ch in str(token):
            if ch.isalpha():
                letters.append(ch)
    letters.reverse()

    out_chars=[]
    for i,ch in enumerate(letters):
        if i%2==0:
            out_chars.append(ch.upper())
        else:
            out_chars.append(ch.lower())
    return"".join(out_chars)

@app.post("/bfhl")
async def bfhl(payload:InputModel):
    try:
        tokens=[str(x) for x in payload.data]

        even_numbers: List[str]=[]
        odd_numbers: List[str]=[]
        special_characters: List[str]=[]
        numbers_for_sum: List[str]=[]

        for t in tokens:
            if is_int_str(t):
                n=int(t)
                numbers_for_sum.append(n)
                if abs(n)%2==0:
                    even_numbers.append(t)
                else:
                    odd_numbers.append(t)
            elif is_alpha_str(t):
                pass
            else:
                special_characters.append(t)
        
        alphabets=to_upper_alphas(tokens)
        total_sum=str(sum(numbers_for_sum))
        concat_string=reverse_alternating_caps(tokens)

        resp={
            "is_success": True,
            "user_id": user_id,
            "email": email,
            "roll_number": roll_number,
            "odd_numbers": odd_numbers,
            "even_numbers": even_numbers,
            "alphabets": alphabets,
            "special_characters": special_characters,
            "sum": total_sum,
            "concat_string": concat_string,
        }
        return JSONResponse(status_code=200,content=resp)
    
    except Exception as e:
        return JSONResponse(
            status_code=200,
            content={
                "is_success": False,
                "user_id": user_id,
                "email": email,
                "roll_number": roll_number,
                "message": f"Failed to process request: {str(e)}",
            },
        )