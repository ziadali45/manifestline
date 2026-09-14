"""Client portal exports, scoped to one client account.

A portal export only ever contains rows reachable from the given
client account: its shipments (via shipper), invoices and shared
documents. Scoping is enforced by joins/filters here, never by
trusting a caller-supplied list.
"""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.errors import refuse


def portal_export(engine: Engine, actor: str, client_account_id: str) -> dict[str, Any]:
    engine.authorize(actor, "portal.export")
    account = engine.get(actor, "client_account", client_account_id)
    shipper_id = account["shipper"]
    shipments = engine.list_rows(actor, "shipment", {"shipper": shipper_id})
    shipment_ids = {str(row["id"]) for row in shipments}
    documents = (
        engine.find_in(actor, "document", "shipment", sorted(shipment_ids)) if shipment_ids else []
    )
    invoices = engine.list_rows(actor, "invoice", {"client_account": client_account_id})
    users = engine.list_rows(actor, "portal_user", {"client_account": client_account_id})
    return {
        "client_account": account,
        "shipments": shipments,
        "documents": documents,
        "invoices": invoices,
        "portal_users": users,
    }


def share_document(
    engine: Engine,
    actor: str,
    document_id: str,
    portal_user_id: str,
    *,
    shared_on: str,
) -> dict[str, Any]:
    """Share a document only with a user of the owning client account."""
    with engine.store.transaction():
        document = engine.get(actor, "document", document_id)
        user = engine.get(actor, "portal_user", portal_user_id)
        shipment_id = document.get("shipment")
        if not shipment_id:
            raise refuse("forbidden", "document is not attached to a shipment")
        if shipment_id:
            shipment = engine.get(actor, "shipment", str(shipment_id))
            account = engine.get(actor, "client_account", str(user["client_account"]))
            if shipment["shipper"] != account["shipper"]:
                raise refuse("forbidden", "document does not belong to the user's client account")
        return engine.create(
            actor,
            "shared_document",
            {
                "document": document_id,
                "portal_user": portal_user_id,
                "shared_on": shared_on,
            },
        )
