"""MUG scientific cognition bridge for LAAP.

The bridge treats MUG as LAAP's scientific cognition service:
identity/physiology/agency remain in LAAP; mathematical research state
and evidence remain in MUG. Transport is deliberately dependency-free.
"""
from __future__ import annotations
from dataclasses import dataclass
import json
from urllib.request import Request, urlopen
from typing import Any


@dataclass
class MUGBridge:
    base_url: str = "http://127.0.0.1:8000"
    timeout: float = 10.0

    def _post(self, path: str, payload: dict) -> dict:
        req = Request(self.base_url.rstrip("/") + path,
                      data=json.dumps(payload).encode("utf-8"),
                      headers={"Content-Type": "application/json"}, method="POST")
        with urlopen(req, timeout=self.timeout) as response:
            return json.loads(response.read().decode("utf-8"))

    def _get(self, path: str) -> dict:
        with urlopen(self.base_url.rstrip("/") + path, timeout=self.timeout) as response:
            return json.loads(response.read().decode("utf-8"))

    def create_life(self, life_id: str) -> dict:
        return self._post("/api/v1/life", {"life_id": life_id})

    def ingest_research_signal(self, life_id: str, signal_id: str,
                               source: str, content: dict,
                               salience: float = .5, confidence: float = .5) -> dict:
        return self._post(f"/api/v1/life/{life_id}/signals", {
            "signal_id": signal_id, "source": source, "type": "research_event",
            "content": content, "salience": salience, "confidence": confidence,
        })

    def set_research_goal(self, life_id: str, goal: str) -> dict:
        return self._post(f"/api/v1/life/{life_id}/goal", {"goal": goal})

    def step(self, life_id: str) -> dict:
        return self._post(f"/api/v1/life/{life_id}/step", {})

    def status(self, life_id: str) -> dict:
        return self._get(f"/api/v1/life/{life_id}")

    def reflection(self, life_id: str) -> dict:
        return self._get(f"/api/v1/life/{life_id}/reflection")
