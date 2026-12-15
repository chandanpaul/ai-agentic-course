import re
from collections import Counter
from dataclasses import dataclass
from math import log

from pydantic import BaseModel, Field, field_validator


@dataclass(frozen=True)
class SampleChunk:
    id: str
    title: str
    source_url: str
    section: str
    text: str


SAMPLE_CHUNKS = (
    SampleChunk(
        id="apollo-11-landing",
        title="Apollo 11 Mission Overview",
        source_url="https://www.nasa.gov/missions/apollo/apollo-11-mission-overview/",
        section="Moon landing",
        text=(
            "Apollo 11 achieved the first crewed Moon landing on July 20, 1969. "
            "Neil Armstrong and Buzz Aldrin landed the lunar module Eagle in the "
            "Sea of Tranquility while Michael Collins remained in lunar orbit in "
            "the command module Columbia."
        ),
    ),
    SampleChunk(
        id="webb-mission",
        title="James Webb Space Telescope",
        source_url="https://science.nasa.gov/mission/webb/",
        section="Mission",
        text=(
            "The James Webb Space Telescope launched on December 25, 2021. It "
            "observes the universe primarily in infrared wavelengths, helping "
            "scientists study early galaxies, star formation, and planetary "
            "atmospheres."
        ),
    ),
    SampleChunk(
        id="webb-orbit",
        title="James Webb Space Telescope",
        source_url="https://science.nasa.gov/mission/webb/",
        section="Orbit and instruments",
        text=(
            "Webb operates near the Sun-Earth Lagrange point 2, called L2, about "
            "1.5 million kilometres from Earth. Its sunshield keeps the telescope "
            "cool for sensitive infrared observations."
        ),
    ),
    SampleChunk(
        id="perseverance-landing",
        title="Mars 2020: Perseverance Rover",
        source_url="https://science.nasa.gov/mission/mars-2020-perseverance/",
        section="Landing and science goals",
        text=(
            "NASA's Perseverance rover landed in Jezero Crater on Mars on "
            "February 18, 2021. The mission searches for signs of ancient "
            "microbial life and collects rock samples for possible future return "
            "to Earth."
        ),
    ),
    SampleChunk(
        id="ingenuity-helicopter",
        title="Mars 2020: Perseverance Rover",
        source_url="https://science.nasa.gov/mission/mars-2020-perseverance/",
        section="Ingenuity",
        text=(
            "Ingenuity was a technology-demonstration helicopter carried to Mars "
            "by Perseverance. In April 2021 it completed the first powered, "
            "controlled flight on another planet."
        ),
    ),
    SampleChunk(
        id="voyager-1",
        title="Voyager Mission",
        source_url="https://science.nasa.gov/mission/voyager/",
        section="Voyager 1",
        text=(
            "Voyager 1 launched in 1977 and entered interstellar space in 2012 "
            "after crossing the heliopause. It continues to send scientific data "
            "from beyond the Sun's heliosphere."
        ),
    ),
    SampleChunk(
        id="international-space-station",
        title="International Space Station",
        source_url="https://www.nasa.gov/international-space-station/",
        section="Orbiting laboratory",
        text=(
            "The International Space Station is a continuously crewed orbital "
            "laboratory. People have lived and worked aboard it continuously "
            "since November 2000, and it orbits Earth about every 90 minutes."
        ),
    ),
)

_TOKEN_PATTERN = re.compile(r"[a-z0-9]+")
_STOP_WORDS = frozenset(
    {
        "a",
        "about",
        "an",
        "and",
        "are",
        "as",
        "at",
        "did",
        "do",
        "for",
        "from",
        "how",
        "i",
        "in",
        "is",
        "it",
        "me",
        "of",
        "on",
        "or",
        "tell",
        "that",
        "the",
        "their",
        "to",
        "was",
        "what",
        "when",
        "where",
        "which",
        "who",
        "why",
        "with",
    }
)


class RagQueryRequest(BaseModel):
    question: str = Field(min_length=3, max_length=500)
    top_k: int = Field(default=3, ge=1, le=5)

    @field_validator("question", mode="before")
    @classmethod
    def strip_question(cls, value: object) -> object:
        return value.strip() if isinstance(value, str) else value


class RagCitation(BaseModel):
    id: str
    title: str
    source_url: str
    section: str
    excerpt: str


class RagQueryResponse(BaseModel):
    answer: str
    citations: list[RagCitation]


def _tokenize(text: str) -> list[str]:
    return [
        token
        for token in _TOKEN_PATTERN.findall(text.lower())
        if token not in _STOP_WORDS
    ]


def query_sample_knowledge_base(
    request: RagQueryRequest,
) -> RagQueryResponse:
    query_terms = set(_tokenize(request.question))
    if not query_terms:
        return RagQueryResponse(
            answer="I couldn't find that in the sample knowledge base.",
            citations=[],
        )

    tokenized_chunks = [_tokenize(chunk.text) for chunk in SAMPLE_CHUNKS]
    document_frequencies = Counter(
        term for tokens in tokenized_chunks for term in set(tokens)
    )
    average_length = sum(map(len, tokenized_chunks)) / len(tokenized_chunks)
    match_counts = [
        len(query_terms.intersection(tokens)) for tokens in tokenized_chunks
    ]
    minimum_matches = (
        2 if len(query_terms) > 1 and max(match_counts, default=0) > 1 else 1
    )
    scored_chunks: list[tuple[float, SampleChunk]] = []

    for chunk, tokens, match_count in zip(
        SAMPLE_CHUNKS, tokenized_chunks, match_counts, strict=True
    ):
        if match_count < minimum_matches:
            continue
        term_frequencies = Counter(tokens)
        score = 0.0
        for term in query_terms:
            frequency = term_frequencies[term]
            if not frequency:
                continue
            doc_frequency = document_frequencies[term]
            inverse_document_frequency = log(
                1
                + (len(SAMPLE_CHUNKS) - doc_frequency + 0.5)
                / (doc_frequency + 0.5)
            )
            length_normalizer = 1.5 * (
                1 - 0.75 + 0.75 * len(tokens) / average_length
            )
            score += (
                inverse_document_frequency
                * frequency
                * (1.5 + 1)
                / (frequency + length_normalizer)
            )
        if score > 0:
            scored_chunks.append((score, chunk))

    ranked_chunks = sorted(
        scored_chunks,
        key=lambda item: (-item[0], item[1].id),
    )[: request.top_k]
    if not ranked_chunks:
        return RagQueryResponse(
            answer="I couldn't find that in the sample knowledge base.",
            citations=[],
        )

    citations = [
        RagCitation(
            id=chunk.id,
            title=chunk.title,
            source_url=chunk.source_url,
            section=chunk.section,
            excerpt=chunk.text,
        )
        for _, chunk in ranked_chunks
    ]
    answer = " ".join(citation.excerpt for citation in citations[:2])
    return RagQueryResponse(answer=answer, citations=citations)
