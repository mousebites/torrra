from dataclasses import asdict, dataclass
from typing import Any, Literal, TypedDict


# TORRENT TYPES
class TorrentDict(TypedDict):
    title: str
    size: float
    seeders: int
    leechers: int
    source: str
    magnet_uri: str | None


@dataclass
class Torrent:
    title: str
    size: float
    seeders: int
    leechers: int
    source: str
    magnet_uri: str | None

    @classmethod
    def from_dict(cls, d: TorrentDict) -> "Torrent":
        return cls(**d)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

@dataclass
class UsenetRelease:
    """
    Represents a Usenet release result from Prowlarr.
    Mirrors Torrent fields where possible for downstream compatibility.
    """

    title: str
    size: int
    source: str
    nzb_url: str
    file_name: str
    protocol: str = "usenet"
    seeders: str = "NZB"   # for UI compatibility
    leechers: str = "NZB"  # for UI compatibility

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "UsenetRelease":
        return cls(
            title=data.get("title", "unknown"),
            size=data.get("size", 0),
            source=data.get("indexer", "unknown"),
            nzb_url=data.get("downloadUrl", ""),
            file_name=data.get("fileName", ""),
        )

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

# INDEXER TYPES
IndexerName = Literal["jackett", "prowlarr"]
DownloaderName = Literal["sabnzbd"]

@dataclass
class Indexer:
    name: IndexerName
    url: str
    api_key: str

@dataclass
class Downloader:
    name: DownloaderName
    url: str 
    api_key: str