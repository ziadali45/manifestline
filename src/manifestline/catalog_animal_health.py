"""Catalogue declarations: animal_health."""

from manifestline.declarations import declare

ANIMAL_HEALTH_CERTIFICATE_APPLICATION = declare(
    "animal_health",
    "animal_health_certificate_application",
    "draft,submitted,examination_booked,certified,rejected",
    "reference:text:r shipment:ref:shipment species:text:r animal_count:count "
    "origin_country:text:r destination_country:text:r fee_cents:cents "
    "applied_on:date",
    transitions=(
        "draft>submitted submitted>examination_booked submitted>rejected "
        "examination_booked>certified examination_booked>rejected"
    ),
)
VETERINARY_INSPECTION = declare(
    "animal_health",
    "veterinary_inspection",
    "scheduled,examining,passed,failed,retest",
    "animal_health_certificate_application:"
    "ref:animal_health_certificate_application:r code:text:r "
    "veterinarian:text:r inspected_on:date:r animals_examined:count "
    "findings_count:count fee_cents:cents",
    transitions=(
        "scheduled>examining examining>passed examining>failed "
        "failed>retest retest>passed retest>failed"
    ),
)
ANIMAL_QUARANTINE_RECORD = declare(
    "animal_health",
    "animal_quarantine_record",
    "booked,admitted,in_quarantine,released,cancelled",
    "animal_health_certificate_application:"
    "ref:animal_health_certificate_application:r reference:text:r "
    "facility_name:text:r admitted_on:date quarantine_days:count "
    "daily_rate_cents:cents total_cents:cents",
    transitions=("booked>admitted booked>cancelled admitted>in_quarantine in_quarantine>released"),
)
DISEASE_TEST_RESULT = declare(
    "animal_health",
    "disease_test_result",
    "sampled,at_lab,reported,confirmed",
    "animal_health_certificate_application:"
    "ref:animal_health_certificate_application:r reference:text:r "
    "disease:enum:foot_and_mouth|avian_influenza|brucellosis|rabies|bluetongue:r "
    "sample_count:count positive_count:count lab_fee_cents:cents tested_on:date",
    transitions="sampled>at_lab at_lab>reported reported>confirmed",
)
VACCINATION_RECORD = declare(
    "animal_health",
    "vaccination_record",
    "planned,administered,certified,expired",
    "animal_health_certificate_application:"
    "ref:animal_health_certificate_application:r reference:text:r "
    "vaccine_name:text:r batch_code:text:r animals_vaccinated:count "
    "cost_cents:cents vaccinated_on:date booster_due_on:date",
    transitions="planned>administered administered>certified certified>expired",
)
LIVESTOCK_MOVEMENT_PERMIT = declare(
    "animal_health",
    "livestock_movement_permit",
    "applied,approved,active,expired,revoked",
    "reference:text:r species:text:r head_count:count from_place:text:r "
    "to_place:text:r permit_fee_cents:cents valid_from:date valid_until:date",
    transitions=(
        "applied>approved applied>revoked approved>active approved>revoked "
        "active>expired active>revoked"
    ),
)
ANIMAL_WELFARE_CHECK = declare(
    "animal_health",
    "animal_welfare_check",
    "scheduled,checking,passed,failed,corrected",
    "animal_health_certificate_application:"
    "ref:animal_health_certificate_application:r code:text:r checker:text:r "
    "checked_on:date journey_hours:count rest_stops:count score_bp:bp "
    "fee_cents:cents",
    transitions=(
        "scheduled>checking checking>passed checking>failed failed>corrected corrected>passed"
    ),
)
DISEASE_OUTBREAK_NOTIFICATION = declare(
    "animal_health",
    "disease_outbreak_notification",
    "suspected,notified,under_control,closed",
    "reference:text:r "
    "disease:enum:foot_and_mouth|avian_influenza|african_swine_fever|"
    "lumpy_skin|anthrax:r region:text:r authority:text affected_count:count "
    "response_cents:cents notified_on:date",
    transitions="suspected>notified notified>under_control under_control>closed",
)

ENTITIES = (
    ANIMAL_HEALTH_CERTIFICATE_APPLICATION,
    VETERINARY_INSPECTION,
    ANIMAL_QUARANTINE_RECORD,
    DISEASE_TEST_RESULT,
    VACCINATION_RECORD,
    LIVESTOCK_MOVEMENT_PERMIT,
    ANIMAL_WELFARE_CHECK,
    DISEASE_OUTBREAK_NOTIFICATION,
)
