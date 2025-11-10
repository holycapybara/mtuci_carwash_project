from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.templating import Jinja2Templates
from capture_lane_area import capture_snapshot
from count_cars import count_cars_in_image
import uvicorn

app = FastAPI(title="Carwash Lane Chatbot")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse("chat.html", {"request": request})


@app.post("/ask")
def ask(message: str = Form(...)):
    text = message.lower().strip()

    if "очередь" in text:
        try:
            snapshot = capture_snapshot()
            count = count_cars_in_image(snapshot)
            reply = f"В очереди сейчас {count} машин."
        except Exception as e:
            reply = f"Не удалось обработать изображения: {e}"
    else:
        reply = "Введите 'очередь' для получения количества машин в очереди"

    return JSONResponse({"reply": reply})


if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)


