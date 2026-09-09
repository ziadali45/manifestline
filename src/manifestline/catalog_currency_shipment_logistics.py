"""Catalogue declarations: currency_shipment_logistics."""

from manifestline.declarations import declare

CURRENCY_SHIPMENT_CONSIGNMENT = declare(
    "currency_shipment_consignment",
    "contracted,counted,shipped,delivered,cancelled",
    "reference:text:r "
    "currency_kind:enum:banknotes|coins|commemorative_notes|polymer_notes|mint_blanks:r "
    "pack_kind:enum:sealed_cassette|tamper_bag|vault_box|coin_tube_carton:r "
    "cassette_count:count freight_cents:cents ship_on:date",
    transitions="contracted>counted contracted>cancelled counted>shipped shipped>delivered",
)
CURRENCY_SHIPMENT_VAULT_LOT = declare(
    "currency_shipment_vault_lot",
    "received,counted,verified,rejected",
    "currency_shipment_consignment:ref:currency_shipment_consignment:r "
    "code:text:r vault_name:text:r cassette_count:count note_grams:grams "
    "counting_cents:cents received_on:date",
    transitions="received>counted received>rejected counted>verified verified>rejected",
)
CURRENCY_SHIPMENT_COUNTING_RUN = declare(
    "currency_shipment_counting_run",
    "queued,counting,banding,bundling,failed",
    "currency_shipment_consignment:ref:currency_shipment_consignment:r "
    "code:text:r machine_name:text:r sorter_count:count counted_grams:grams "
    "reject_bp:bp counting_cents:cents counted_on:date",
    transitions="queued>counting counting>banding banding>bundling counting>failed failed>queued",
)
CURRENCY_SHIPMENT_AUTHENTICITY_ASSAY = declare(
    "currency_shipment_authenticity_assay",
    "sampled,scanned,passed,failed,retested",
    "currency_shipment_consignment:ref:currency_shipment_consignment:r "
    "code:text:r authenticity_bp:bp soiling_bp:bp sample_count:count "
    "assay_cents:cents assayed_on:date",
    transitions="sampled>scanned scanned>passed scanned>failed failed>retested "
    "retested>passed retested>failed",
)
CURRENCY_SHIPMENT_SEALING_RUN = declare(
    "currency_shipment_sealing_run",
    "queued,sealing,strapping,labelling,failed",
    "currency_shipment_consignment:ref:currency_shipment_consignment:r "
    "code:text:r "
    "seal_kind:enum:numbered_seal|tamper_tape|heat_seal|wax_seal:r "
    "station_count:count sealed_grams:grams sealing_cents:cents "
    "sealed_on:date",
    transitions="queued>sealing sealing>strapping strapping>labelling sealing>failed failed>queued",
)
CURRENCY_SHIPMENT_CENTRAL_BANK_CERTIFICATE = declare(
    "currency_shipment_central_bank_certificate",
    "drafted,declared,verified,rejected",
    "currency_shipment_consignment:ref:currency_shipment_consignment:r "
    "code:text:r "
    "certificate_kind:enum:issuance|destruction|import_permit|audit:r "
    "branch_count:count certificate_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
CURRENCY_SHIPMENT_VAULT_RECEIPT = declare(
    "currency_shipment_vault_receipt",
    "expected,received,stored,released,breached",
    "currency_shipment_consignment:ref:currency_shipment_consignment:r "
    "code:text:r strongroom_name:text:r cassette_count:count "
    "stored_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released "
    "received>breached breached>stored",
)
CURRENCY_SHIPMENT_CASSETTE_PACKING_ORDER = declare(
    "currency_shipment_cassette_packing_order",
    "requested,lined,filled,sealed,despatched,cancelled",
    "currency_shipment_consignment:ref:currency_shipment_consignment:r "
    "code:text:r cassette_count:count packed_grams:grams packing_cents:cents "
    "ordered_on:date",
    transitions="requested>lined requested>cancelled lined>filled filled>sealed sealed>despatched",
)
