# Database design (Firestore) and RDBMS mapping

This document explains the Firestore structure used and how it maps to a relational model if you prefer RDBMS.

Firestore collections
- channels (collection)
  - document id: channel_id (also used as api_key by default)
  - fields: name, description, api_key
  - subcollection: fields
    - documents: field metadata (name, key)
  - subcollection: feeds
    - documents: each datapoint with fields: { timestamp: ISO string, fields: {fieldKey: value, ...} }

Why this design
- Firestore is schemaless and suitable for IoT time-series because it scales and is managed on Firebase.
- We keep channel metadata and fields together; feeds are stored under channel's feeds subcollection for efficient queries by channel.

RDBMS mapping (conceptual)
- channels table: id (PK), name, description, api_key
- fields table: id (PK), channel_id (FK -> channels.id), name, key
- feeds table: id (PK), channel_id (FK), timestamp, (store fields as JSON column or normalized in feed_values)
- feed_values table (optional normalized): id, feed_id (FK), field_id (FK), value

Notes on normalization
- For many IoT systems storing time-series, storing the payload as a JSON column is common and simpler.
- If you need complex queries on individual fields, normalize into `feed_values` (one row per field per datapoint).
