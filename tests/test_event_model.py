from src.vestamarket.models import VentaTPVEvent


def test_venta_event_required_fields():
    event = VentaTPVEvent.create(
        id_tienda="TIENDA_MADRID_01",
        id_articulo="SKU-LAPTOP-001",
        cantidad=1,
        importe_total=100.5,
        canal="TIENDA_FISICA",
    )
    payload = event.to_dict()
    assert payload["id_ticket"].startswith("TCK-")
    assert payload["id_tienda"] == "TIENDA_MADRID_01"
    assert payload["importe_total"] == 100.5
    assert "timestamp_creacion" in payload
