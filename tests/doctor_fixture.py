"""Offline provider for the disposable Plant Doctor E2E container only."""
import base64
import json
import httpx
import uvicorn
import vision
from openai import OpenAI


def respond(request):
    body = json.loads(request.content)
    assert body["store"] is False
    prompt, photo = body["input"][0]["content"]
    data = json.loads(prompt["text"])
    assert data["plant"] == "Basil"
    assert base64.b64decode(photo["image_url"].split(",")[1]).startswith(b"\xff\xd8")
    if data["symptoms"] == "timeout":
        raise httpx.ReadTimeout("test timeout", request=request)
    if data["symptoms"] == "busy":
        return httpx.Response(429, json={"error": {"message": "test limit"}})
    report = dict(status="possible_issue", observations=["Fixture observation"],
                  possible_causes=["Uneven light"], care=["Check light levels."],
                  questions=["Has the pot moved?"], supplies=["pot"])
    if data["symptoms"] == "unclear":
        report.update(status="needs_photo", questions=["Can you take a clearer photo?"])
    return httpx.Response(200, json=dict(
        id="resp_test", created_at=1, object="response", model=body["model"],
        status="completed", output=[dict(
            id="msg_test", type="message", status="completed", role="assistant",
            content=[dict(type="output_text", text=json.dumps(report), annotations=[])])]))


if __name__ == "__main__":
    vision.OpenAI = lambda **kwargs: OpenAI(
        http_client=httpx.Client(transport=httpx.MockTransport(respond)), **kwargs)
    uvicorn.run("main:app", host="0.0.0.0", port=8000)

