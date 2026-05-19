#!/bin/bash

sudo apt update -y
sudo apt install python3-pip git -y

cd /home/ubuntu

git clone https://github.com/Sudha012003/hobby-agent.git hobby-agent

cd hobby-agent/app

pip3 install -r requirements.txt

echo "GROQ_API_KEY=${groq_api_key}" > .env

nohup python3 -m uvicorn main:app --host 0.0.0.0 --port 8000 &