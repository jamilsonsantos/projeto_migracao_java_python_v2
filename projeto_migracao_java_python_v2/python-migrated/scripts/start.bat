@echo off
pip install -r requirements.txt
uvicorn src.app.main:app --reload
