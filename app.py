from fastapi import FastAPI, Response
from pydantic import BaseModel
from weasyprint import HTML

app = FastAPI()


class RenderRequest(BaseModel):
    html: str
    base_url: str | None = None


@app.post("/render")
def render_pdf(req: RenderRequest):

    pdf = HTML(
        string=req.html,
        base_url=req.base_url
    ).write_pdf()

    return Response(
        content=pdf,
        media_type="application/pdf"
    )
