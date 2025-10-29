import os
from typing import Optional, List, Dict, Any
import firebase_admin
from firebase_admin import credentials, firestore
from app.core.config import settings
import threading


_init_lock = threading.Lock()


class FirestoreRepo:
    def __init__(self):
        # initialize firebase app once
        if not firebase_admin._apps:
            with _init_lock:
                if not firebase_admin._apps:
                    cred_path = os.getenv("FIREBASE_CREDENTIALS") or settings.FIREBASE_CREDENTIALS
                    if cred_path:
                        cred = credentials.Certificate(cred_path)
                        firebase_admin.initialize_app(cred, {
                            'projectId': settings.FIRESTORE_PROJECT or None
                        })
                    else:
                        # try default app (e.g., Cloud Run with service account)
                        firebase_admin.initialize_app()

        self.db = firestore.client()

    # Channels
    def create_channel(self, name: str, description: Optional[str] = None) -> Dict[str, Any]:
        doc_ref = self.db.collection("channels").document()
        api_key = doc_ref.id  # simple api_key == id for now
        payload = {"name": name, "description": description, "api_key": api_key}
        doc_ref.set(payload)
        payload.update({"id": doc_ref.id})
        payload["fields"] = []
        return payload

    def list_channels(self) -> List[Dict[str, Any]]:
        docs = self.db.collection("channels").stream()
        res = []
        for d in docs:
            data = d.to_dict()
            data.update({"id": d.id})
            # load fields subcollection
            fields = []
            for f in self.db.collection("channels").document(d.id).collection("fields").stream():
                fd = f.to_dict(); fd.update({"id": f.id}); fields.append(fd)
            data["fields"] = fields
            res.append(data)
        return res

    def add_field(self, channel_id: str, name: str, key: str) -> Optional[Dict[str, Any]]:
        ch_ref = self.db.collection("channels").document(channel_id)
        if not ch_ref.get().exists:
            return None
        fref = ch_ref.collection("fields").document()
        fref.set({"name": name, "key": key})
        d = {"id": fref.id, "name": name, "key": key}
        return d

    def list_fields(self, channel_id: str) -> Optional[List[Dict[str, Any]]]:
        ch_ref = self.db.collection("channels").document(channel_id)
        if not ch_ref.get().exists:
            return None
        fields = []
        for f in ch_ref.collection("fields").stream():
            fd = f.to_dict(); fd.update({"id": f.id}); fields.append(fd)
        return fields

    # Data ingestion and retrieval
    def add_datapoint(self, channel_id: str, datapoint: Dict[str, Any]) -> bool:
        ch_ref = self.db.collection("channels").document(channel_id)
        if not ch_ref.get().exists:
            return False
        dref = self.db.collection("channels").document(channel_id).collection("feeds").document()
        dref.set(datapoint)
        return True

    def get_feeds(self, channel_id: str, limit: int = 100) -> Optional[List[Dict[str, Any]]]:
        ch_ref = self.db.collection("channels").document(channel_id)
        if not ch_ref.get().exists:
            return None
        q = ch_ref.collection("feeds").order_by("timestamp", direction=firestore.Query.DESCENDING).limit(limit)
        docs = q.stream()
        res = []
        for d in docs:
            item = d.to_dict(); item.update({"id": d.id}); res.append(item)
        return res

    def get_last(self, channel_id: str) -> Optional[Dict[str, Any]]:
        feeds = self.get_feeds(channel_id, limit=1)
        if not feeds:
            return None
        return feeds[0]

    def get_channel_by_api_key(self, api_key: str) -> Optional[str]:
        # api_key stored on channel doc; simple query
        docs = self.db.collection("channels").where("api_key", "==", api_key).limit(1).stream()
        for d in docs:
            return d.id
        return None
