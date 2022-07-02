"""Catalogue declarations: demurrage."""

from manifestline.declarations import declare

DEMURRAGE_CASE = declare(
    "demurrage",
    "demurrage_case",
    "open,accruing,invoiced,disputed,settled",
    "reference:text:r shipment:ref:shipment container:ref:container "
    "container_number:text port_code:text:r "
    "charge_kind:enum:demurrage|detention|storage:r free_days:count "
    "chargeable_days:count accrued_cents:cents opened_on:date",
    transitions=(
        ("open", "accruing"),
        ("open", "settled"),
        ("accruing", "invoiced"),
        ("accruing", "disputed"),
        ("invoiced", "disputed"),
        ("invoiced", "settled"),
        ("disputed", "accruing"),
        ("disputed", "settled"),
    ),
)
FREE_TIME_AGREEMENT = declare(
    "demurrage",
    "free_time_agreement",
    "draft,active,expired,terminated",
    "reference:text:r carrier:ref:carrier client_account:ref:client_account "
    "port_code:text:r free_days:count:r daily_rate_cents:cents:r "
    "effective_on:date expires_on:date",
    transitions=(
        ("draft", "active"),
        ("draft", "terminated"),
        ("active", "expired"),
        ("active", "terminated"),
    ),
)
DETENTION_INVOICE = declare(
    "demurrage",
    "detention_invoice",
    "draft,issued,paid,waived,void",
    "number:text:r demurrage_case:ref:demurrage_case:r invoice:ref:invoice "
    "days_billed:count:r daily_rate_cents:cents total_cents:cents:r due_on:date",
    transitions=(
        ("draft", "issued"),
        ("draft", "void"),
        ("issued", "paid"),
        ("issued", "waived"),
        ("issued", "void"),
    ),
)
WAIVER_REQUEST = declare(
    "demurrage",
    "waiver_request",
    "requested,under_review,approved,rejected,applied",
    "reference:text:r demurrage_case:ref:demurrage_case:r "
    "reason:enum:port_congestion|customs_hold|carrier_delay|force_majeure|commercial:r "
    "days_requested:count:r amount_cents:cents requested_on:date",
    transitions=(
        ("requested", "under_review"),
        ("requested", "rejected"),
        ("under_review", "approved"),
        ("under_review", "rejected"),
        ("approved", "applied"),
    ),
)
TARIFF_CLOCK = declare(
    "demurrage",
    "tariff_clock",
    "running,paused,expired,stopped",
    "reference:text:r demurrage_case:ref:demurrage_case:r "
    "clock_kind:enum:demurrage|detention|storage:r started_on:date:r "
    "free_days:count:r elapsed_days:count daily_rate_cents:cents",
    transitions=(
        ("running", "paused"),
        ("running", "expired"),
        ("running", "stopped"),
        ("paused", "running"),
        ("paused", "stopped"),
    ),
)
STORAGE_CHARGE = declare(
    "demurrage",
    "storage_charge",
    "estimated,accruing,invoiced,settled,waived",
    "reference:text:r demurrage_case:ref:demurrage_case container:ref:container "
    "location_code:text:r days_stored:count:r daily_rate_cents:cents:r "
    "total_cents:cents stored_from:date",
    transitions=(
        ("estimated", "accruing"),
        ("estimated", "waived"),
        ("accruing", "invoiced"),
        ("accruing", "waived"),
        ("invoiced", "settled"),
        ("invoiced", "waived"),
    ),
)
DEMURRAGE_DISPUTE = declare(
    "demurrage",
    "demurrage_dispute",
    "raised,evidence_review,upheld,rejected,withdrawn",
    "reference:text:r demurrage_case:ref:demurrage_case:r "
    "grounds:enum:free_time_miscount|wrong_tariff|container_unavailable|duplicate_charge:r "
    "disputed_cents:cents:r raised_on:date evidence_count:count",
    transitions=(
        ("raised", "evidence_review"),
        ("raised", "withdrawn"),
        ("evidence_review", "upheld"),
        ("evidence_review", "rejected"),
        ("evidence_review", "withdrawn"),
    ),
)
CLOCK_PAUSE = declare(
    "demurrage",
    "clock_pause",
    "requested,active,ended,rejected",
    "reference:text:r tariff_clock:ref:tariff_clock:r "
    "reason:enum:customs_exam|port_closure|holiday|carrier_fault:r "
    "paused_days:count starts_on:date ends_on:date",
    transitions=(
        ("requested", "active"),
        ("requested", "rejected"),
        ("active", "ended"),
    ),
)

ENTITIES = (
    DEMURRAGE_CASE,
    FREE_TIME_AGREEMENT,
    DETENTION_INVOICE,
    WAIVER_REQUEST,
    TARIFF_CLOCK,
    STORAGE_CHARGE,
    DEMURRAGE_DISPUTE,
    CLOCK_PAUSE,
)
