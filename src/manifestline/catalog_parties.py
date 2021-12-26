"""Catalogue declarations: parties."""

from manifestline.declarations import declare

SHIPPER = declare(
    "parties",
    "shipper",
    "active,suspended,closed",
    "code:text:r name:text:r country:text:r city:text email:text "
    "credit_limit_cents:cents payment_terms_days:count tax_id:text",
)
CONSIGNEE = declare(
    "parties",
    "consignee",
    "active,suspended,closed",
    "code:text:r name:text:r country:text:r city:text email:text phone:text importer_code:text",
)
NOTIFY_PARTY = declare(
    "parties",
    "notify_party",
    "active,closed",
    "name:text:r shipment_ref:text country:text email:text phone:text",
)
OVERSEAS_AGENT = declare(
    "parties",
    "overseas_agent",
    "active,suspended,closed",
    "code:text:r name:text:r country:text:r city:text email:text commission_bp:bp",
)
CUSTOMS_BROKER = declare(
    "parties",
    "customs_broker",
    "active,suspended,closed",
    "code:text:r name:text:r licence_no:text:r country:text email:text fee_cents:cents",
)
CLIENT_ACCOUNT = declare(
    "parties",
    "client_account",
    "open,on_hold,closed",
    "code:text:r shipper:ref:shipper:r currency:text:r credit_limit_cents:cents "
    "balance_cents:cents opened_on:date",
)
CREDIT_REVIEW = declare(
    "parties",
    "credit_review",
    "requested,approved,rejected,expired",
    "client_account:ref:client_account:r requested_limit_cents:cents:r "
    "approved_limit_cents:cents reviewed_on:date reviewer:text",
)
PARTY_ADDRESS = declare(
    "parties",
    "party_address",
    "active,closed",
    "party_name:text:r line_one:text:r city:text:r country:text:r postcode:text is_primary:bool",
)

ENTITIES = (
    SHIPPER,
    CONSIGNEE,
    NOTIFY_PARTY,
    OVERSEAS_AGENT,
    CUSTOMS_BROKER,
    CLIENT_ACCOUNT,
    CREDIT_REVIEW,
    PARTY_ADDRESS,
)
