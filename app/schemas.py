"""Request and response models for Pioneer Daily."""

from __future__ import annotations

from pydantic import BaseModel, Field


class QuizQuestion(BaseModel):
    """One quiz question as the client sees it: no answer included."""

    q: str
    options: list[str]


class LessonResponse(BaseModel):
    """Today's lesson, in the requested language."""

    id: str
    topic: str
    source: str
    date: str
    day: int
    lang: str
    title: str
    text: str
    questions: list[QuizQuestion]


class QuizSubmitRequest(BaseModel):
    """One submitted quiz: the lesson, the answers, the language,
    and the Pi access token that proves who is answering."""

    lesson_id: str = Field(..., min_length=1, max_length=120)
    answers: list[int] = Field(
        ...,
        min_length=3,
        max_length=3,
        description="One answer index per question, in order.",
    )
    lang: str = Field(
        default="en",
        description="The language the quiz was answered in: en, yo or pcm.",
    )
    access_token: str = Field(
        ...,
        min_length=1,
        max_length=2000,
        description="The access token returned by Pi.authenticate.",
    )


class QuizSubmitResponse(BaseModel):
    """The score for a submitted quiz, with the streak after it."""

    lesson_id: str
    score: int
    total: int
    correct: list[bool]
    streak: int
    total_days: int


class StreakResponse(BaseModel):
    """A user's streak: consecutive days, total days, last day done."""

    username: str
    streak: int
    total_days: int
    last_completed: str | None


class PiStatusResponse(BaseModel):
    """Honest Pi integration state."""

    pi_auth: str
    pi_payments: str
    reason: str
    next_steps: list[str]


class PiVerifyRequest(BaseModel):
    """An access token from Pi.authenticate, to be confirmed."""

    access_token: str = Field(
        ...,
        min_length=1,
        max_length=2000,
        description=(
            "The access token returned by Pi.authenticate. It is "
            "checked against the Pi Platform API and never stored."
        ),
    )


class PiVerifyResponse(BaseModel):
    """A username the Pi Platform API itself confirmed."""

    uid: str = Field(..., description="App-local user id from Pi.")
    username: str = Field(..., description="Verified Pi username.")
    verified: bool = Field(
        default=True,
        description="True: the Platform API confirmed this user.",
    )
