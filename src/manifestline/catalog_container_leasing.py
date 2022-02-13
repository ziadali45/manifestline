"""Catalogue declarations: container_leasing."""

from manifestline.declarations import declare

LEASE_AGREEMENT = declare(
    "container_leasing",
    "lease_agreement",
    "draft,signed,active,terminated,expired",
    "reference:text:r client_account:ref:client_account lessee_name:text:r "
    "starts_on:date:r ends_on:date units:count monthly_rate_cents:cents "
    "deposit_cents:cents",
    transitions=(
        ("draft", "signed"),
        ("signed", "active"),
        ("active", "terminated"),
        ("active", "expired"),
    ),
)
CONTAINER_LEASE_UNIT = declare(
    "container_leasing",
    "container_lease_unit",
    "reserved,on_hire,off_hire,returned,damaged",
    "lease_agreement:ref:lease_agreement:r container:ref:container "
    "code:text:r equipment_type:enum:20gp|40gp|40hc|reefer|open_top:r "
    "daily_rate_cents:cents on_hire_on:date",
    transitions=(
        ("reserved", "on_hire"),
        ("on_hire", "off_hire"),
        ("on_hire", "damaged"),
        ("off_hire", "returned"),
        ("damaged", "returned"),
    ),
)
LEASE_INVOICE_RUN = declare(
    "container_leasing",
    "lease_invoice_run",
    "draft,generated,sent,paid,void",
    "lease_agreement:ref:lease_agreement:r invoice:ref:invoice number:text:r "
    "period_on:date:r units:count total_cents:cents",
    transitions=(
        ("draft", "generated"),
        ("generated", "sent"),
        ("generated", "void"),
        ("sent", "paid"),
    ),
)
DAMAGE_SURVEY = declare(
    "container_leasing",
    "damage_survey",
    "booked,surveyed,quoted,closed,disputed",
    "container_lease_unit:ref:container_lease_unit:r reference:text:r "
    "surveyor:text:r severity:enum:minor|major|structural damage_count:count "
    "survey_fee_cents:cents surveyed_on:date",
    transitions=(
        ("booked", "surveyed"),
        ("surveyed", "quoted"),
        ("surveyed", "disputed"),
        ("quoted", "closed"),
        ("disputed", "closed"),
    ),
)
REPAIR_ESTIMATE = declare(
    "container_leasing",
    "repair_estimate",
    "drafted,sent,approved,rejected,completed",
    "damage_survey:ref:damage_survey:r reference:text:r labour_cents:cents "
    "parts_cents:cents total_cents:cents repair_days:count valid_until:date",
    transitions=(
        ("drafted", "sent"),
        ("sent", "approved"),
        ("sent", "rejected"),
        ("approved", "completed"),
    ),
)
OFFHIRE_NOTICE = declare(
    "container_leasing",
    "offhire_notice",
    "issued,acknowledged,inspected,closed,disputed",
    "container_lease_unit:ref:container_lease_unit:r reference:text:r "
    "depot:text:r notice_on:date:r notice_days:count offhire_cents:cents",
    transitions=(
        ("issued", "acknowledged"),
        ("acknowledged", "inspected"),
        ("inspected", "closed"),
        ("inspected", "disputed"),
        ("disputed", "closed"),
    ),
)
INTERCHANGE_RECEIPT = declare(
    "container_leasing",
    "interchange_receipt",
    "issued,signed,disputed,closed",
    "container_lease_unit:ref:container_lease_unit:r number:text:r "
    "depot:text:r direction:enum:in|out:r seal_number:text fee_cents:cents "
    "exchanged_on:date",
    transitions=(
        ("issued", "signed"),
        ("signed", "closed"),
        ("signed", "disputed"),
        ("disputed", "closed"),
    ),
)
LEASE_RENEWAL = declare(
    "container_leasing",
    "lease_renewal",
    "proposed,negotiating,agreed,rejected,expired",
    "lease_agreement:ref:lease_agreement:r reference:text:r "
    "new_monthly_rate_cents:cents term_months:count uplift_bp:bp "
    "proposed_on:date",
    transitions=(
        ("proposed", "negotiating"),
        ("proposed", "expired"),
        ("negotiating", "agreed"),
        ("negotiating", "rejected"),
    ),
)

ENTITIES = (
    LEASE_AGREEMENT,
    CONTAINER_LEASE_UNIT,
    LEASE_INVOICE_RUN,
    DAMAGE_SURVEY,
    REPAIR_ESTIMATE,
    OFFHIRE_NOTICE,
    INTERCHANGE_RECEIPT,
    LEASE_RENEWAL,
)
