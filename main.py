import os
from fastapi import FastAPI,Request
from slack_bolt import App
from slack_bolt.adapter.fastapi import SlackRequestHandler
from dotenv import load_dotenv

#load environment variables
load_dotenv()

#initialize slack app

app=App(
    token=os.environ.get("SLACK_BOT_TOKEN"),
    signing_secret=os.environ.get("SLACK_SIGNING_SECRET")
)

api=FastAPI()
handler=SlackRequestHandler(app)

#Define the slash command handler 
@app.command("/ask-data")
def handle_ask_data(ack,respond,command):
    ack()

    question=command.get("text","")
    respond(f"You asked:'{question}'.I am thinking...")

#Fast api end points
@api.post("/slack/events")
async def slack_events(req:Request):
    return await handler.handle(req)

if __name__=="__main__":
    import uvicorn
    uvicorn.run(api,host="0.0.0.0",port=3000)

