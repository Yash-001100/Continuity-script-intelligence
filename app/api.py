from fastapi import APIRouter, UploadFile
from .script_parser import split_into_scenes
from .utils import extract_text
from .call_sheet import parse_call_sheet


router = APIRouter()



@router.post("/parse-script")
async def parse_script(file: UploadFile):

    text = extract_text(file)

    scenes = split_into_scenes(text)


    return {

        "scene_count":len(scenes),

        "scenes":scenes

    }



@router.post("/parse-call-sheet")
async def parse_call_sheet_api(
        file: UploadFile):


    text = extract_text(file)


    result = parse_call_sheet(text)


    return result
    