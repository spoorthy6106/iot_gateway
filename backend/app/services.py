from app.repositories.firestore_repo import FirestoreRepo
from app import schemas
from typing import Optional, List, Dict, Any

repo = FirestoreRepo()


class ChannelService:
    def create_channel(self, payload: schemas.ChannelCreate) -> Dict[str, Any]:
        ch = repo.create_channel(payload.name, payload.description)
        return ch

    def list_channels(self) -> List[Dict[str, Any]]:
        return repo.list_channels()

    def add_field(self, channel_id: str, payload: schemas.FieldCreate) -> Optional[Dict[str, Any]]:
        return repo.add_field(channel_id, payload.name, payload.key)

    def list_fields(self, channel_id: str) -> Optional[List[Dict[str, Any]]]:
        return repo.list_fields(channel_id)

    def ingest_data(self, channel_id: Optional[str], api_key: Optional[str], data: Dict[str, Any]) -> bool:
        # map api_key to channel_id if necessary
        if api_key and not channel_id:
            channel_id = repo.get_channel_by_api_key(api_key)
            if not channel_id:
                return False
        if not channel_id:
            return False
        # store datapoint
        return repo.add_datapoint(channel_id, data)

    def get_feeds(self, channel_id: str, limit: int = 100) -> Optional[List[Dict[str, Any]]]:
        return repo.get_feeds(channel_id, limit)

    def get_last(self, channel_id: str) -> Optional[Dict[str, Any]]:
        return repo.get_last(channel_id)


channel_service = ChannelService()
