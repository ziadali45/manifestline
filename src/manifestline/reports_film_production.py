"""Reports: film_production, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "film-production-pipeline": (
            "shipments_by_state=count:film_shipment.state",
            "camera_packages_by_format=count:film_camera_package.format",
            "generator_hires_by_state=count:film_generator_hire.state",
        ),
        "film-production-by-department": (
            "freight_by_department=totals:film_shipment.department:freight_cents:!cancelled",
            "freight_total_cents=money:film_shipment.freight_cents:freight_known",
        ),
        "film-production-camera-costs": (
            "on_set_camera_totals=field_totals:film_camera_package(rental_cents,lens_count):on_set",
            "hire_cents_by_state=totals:film_generator_hire.state:hire_cents",
        ),
    }
)
film_production_pipeline = REGISTRY["film-production-pipeline"]
film_production_by_department = REGISTRY["film-production-by-department"]
film_production_camera_costs = REGISTRY["film-production-camera-costs"]
