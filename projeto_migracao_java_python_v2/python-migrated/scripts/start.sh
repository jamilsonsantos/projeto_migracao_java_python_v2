#!/usr/bin/env bash
pip install -r requirements.txt
uvicorn src.app.main:app --reload
