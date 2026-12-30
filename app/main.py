"""FastAPI entry. The routes live in the router files.

Story: a caller hits health, analytics, or a spending question.
Steps: create the app, include health, include analytics, include questions.
"""

from fastapi import FastAPI

from app.routers import analytics, health, questions

app = FastAPI(
    title="Receipt Intelligence API",
    description=(
        "Spending analytics and grounded natural-language Q&A over categorized "
        "receipt JSON. Schemas: docs/analytics-schema.md; Q&A: docs/question-answering.md."
    ),
)

# Step 1: health
app.include_router(health.router)
# Step 2: analytics
app.include_router(analytics.router)
# Step 3: questions
app.include_router(questions.router)
