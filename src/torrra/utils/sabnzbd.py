from __future__ import annotations

import httpx
from urllib.parse import urljoin


class SabnzbdClient:
    """
    Async client for interacting with a SABnzbd instance.

    Provides methods to add downloads, query the active queue,
    inspect completed history, and control the queue globally.
    """

    def __init__(self, base_url: str, api_key: str) -> None:
        """
        Initialize a SabnzbdClient.

        Args:
            base_url: Base URL to SABnzbd, e.g. "http://localhost:8080/".
            api_key: API key for authentication.
        """
        if not base_url.endswith("/"):
            base_url += "/"
        self.base_url = urljoin(base_url, "api")
        self.api_key = api_key

    async def add_url(self, url: str) -> dict:
        """
        Add an NZB URL to SABnzbd for download.

        Args:
            url: Direct NZB download URL.

        Returns:
            Parsed JSON response from SABnzbd.
        """
        params = {
            "mode": "addurl",
            "name": url,
            "apikey": self.api_key,
            "output": "json",
        }
        async with httpx.AsyncClient() as client:
            resp = await client.get(self.base_url, params=params)
            resp.raise_for_status()
            return resp.json()

    async def queue(self) -> dict:
        """
        Retrieve the current download queue.

        Returns:
            Parsed JSON response with queue details.
        """
        params = {"mode": "queue", "apikey": self.api_key, "output": "json"}
        async with httpx.AsyncClient() as client:
            resp = await client.get(self.base_url, params=params)
            resp.raise_for_status()
            return resp.json()

    async def history(self, start: int = 0, limit: int = 10) -> dict:
        """
        Retrieve download history.

        Args:
            start: Starting offset for history entries.
            limit: Number of entries to return.

        Returns:
            Parsed JSON response with history details.
        """
        params = {
            "mode": "history",
            "start": start,
            "limit": limit,
            "apikey": self.api_key,
            "output": "json",
        }
        async with httpx.AsyncClient() as client:
            resp = await client.get(self.base_url, params=params)
            resp.raise_for_status()
            return resp.json()

    async def get_job(self, nzo_id: str) -> dict:
        """
        Retrieve details about a specific job in the queue.

        Args:
            nzo_id: The SABnzbd NZO_ID of the job.

        Returns:
            Parsed JSON response containing job details.
        """
        params = {
            "mode": "queue",
            "nzo_ids": nzo_id,
            "apikey": self.api_key,
            "output": "json",
        }
        async with httpx.AsyncClient() as client:
            resp = await client.get(self.base_url, params=params)
            resp.raise_for_status()
            return resp.json()

    async def pause_all(self) -> dict:
        """
        Pause all active downloads.

        Returns:
            Parsed JSON response from SABnzbd.
        """
        params = {"mode": "pause", "apikey": self.api_key, "output": "json"}
        async with httpx.AsyncClient() as client:
            resp = await client.get(self.base_url, params=params)
            resp.raise_for_status()
            return resp.json()

    async def resume_all(self) -> dict:
        """
        Resume all paused downloads.

        Returns:
            Parsed JSON response from SABnzbd.
        """
        params = {"mode": "resume", "apikey": self.api_key, "output": "json"}
        async with httpx.AsyncClient() as client:
            resp = await client.get(self.base_url, params=params)
            resp.raise_for_status()
            return resp.json()
