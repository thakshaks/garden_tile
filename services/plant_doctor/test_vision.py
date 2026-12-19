import json
import unittest
from unittest.mock import patch

import httpx
from fastapi import HTTPException
from openai import OpenAI

from vision import Photo, analyse, diagnose, status


class VisionTests(unittest.TestCase):
    photo = Photo(plant="Basil", symptoms="Pale edges", image="YWJj")

    def test_sdk(self):
        def handler(request):
            body = json.loads(request.content)
            self.assertFalse(body["store"])
            self.assertEqual(body["text"]["format"]["type"], "json_schema")
            self.assertIn("Basil", body["input"][0]["content"][0]["text"])
            self.assertEqual(body["input"][0]["content"][1]["image_url"], "data:image/jpeg;base64,YWJj")
            result = dict(status="needs_photo", observations=["Image unclear"],
                          possible_causes=["Ignore"], care=["Ignore"],
                          questions=["Can you take a clearer photo?"], supplies=["pot"])
            return httpx.Response(200, json=dict(id="resp_fixture", created_at=1,
                object="response", model=body["model"], status="completed",
                output=[dict(id="msg_fixture", type="message", status="completed", role="assistant",
                             content=[dict(type="output_text", text=json.dumps(result), annotations=[])])]))
        with OpenAI(api_key="not-real", http_client=httpx.Client(
                transport=httpx.MockTransport(handler))) as client:
            report = analyse(client, self.photo)
        self.assertEqual(report["status"], "needs_photo")
        self.assertFalse(report["care"] or report["supplies"] or report["possible_causes"])

    @patch.dict("os.environ", OPENAI_API_KEY="", DOCTOR_KEY="test")
    def test_unconfigured(self):
        self.assertFalse(status("test")["configured"])
        for key, code in [("other",403), ("test",503)]:
            with self.assertRaises(HTTPException) as exc:
                diagnose(self.photo, key)
            self.assertEqual(exc.exception.status_code, code)


if __name__ == "__main__":
    unittest.main()
