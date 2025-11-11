
import os
import shutil
import uuid
from fastapi import APIRouter, File, HTTPException, UploadFile, status 
from app.services.file_storage import save_uploaded_image

router = APIRouter(prefix='/upload', tags=['uploads'])

MEDIA_DIR = "app/media"

@router.post('/bytes')
async def upload_bytes(file:bytes = File(...)):
    return {
        "file_name": "Archivo subido",
        "size_byte": len(file)
    }

@router.post('/file')
async def upload_file(file:UploadFile  = File(...)):
    return {
        "file_name": file.filename,
        "content_type": file.content_type
    }

@router.post('/save')
async def save_file(file:UploadFile = File(...)):
    saved = save_uploaded_image(file)

    return {
        "filename": saved['filename'],
        "content_type": saved['content_type'],
        "url": saved['url']
    }