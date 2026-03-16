from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel, Field
from jinja2 import Environment, FileSystemLoader, StrictUndefined, TemplateNotFound
from weasyprint import HTML

APP_DIR = Path(__file__).resolve().parent
TEMPLATES_DIR = APP_DIR / "templates"

app = FastAPI()

jinja_env = Environment(
    loader=FileSystemLoader(str(TEMPLATES_DIR)),
    undefined=StrictUndefined,
    autoescape=True,
)


class RenderRequest(BaseModel):
    html: str
    base_url: str | None = None


class RenderTemplateRequest(BaseModel):
    template: str = Field(..., description="Template-Datei aus templates/")
    data: dict[str, Any] = Field(default_factory=dict)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/render")
def render_pdf(req: RenderRequest):
    pdf = HTML(
        string=req.html,
        base_url=req.base_url,
    ).write_pdf()

    return Response(
        content=pdf,
        media_type="application/pdf",
    )


@app.post("/render-template")
def render_template_pdf(req: RenderTemplateRequest):
    # Block path traversal
    if ".." in req.template or req.template.startswith("/"):
        raise HTTPException(status_code=400, detail="Invalid template path")

    if not req.template.endswith(".html"):
        raise HTTPException(status_code=400, detail="Only .html templates allowed")

    try:
        template = jinja_env.get_template(req.template)
    except TemplateNotFound:
        raise HTTPException(status_code=404, detail="Template not found")

    rendered_html = template.render(**req.data)

    pdf = HTML(
        string=rendered_html,
        base_url=str(TEMPLATES_DIR),
    ).write_pdf()

    return Response(
        content=pdf,
        media_type="application/pdf",
        headers={"Content-Disposition": 'inline; filename="document.pdf"'},
    )
