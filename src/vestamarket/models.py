from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from typing import Dict, Any
import json
import uuid

@dataclass(frozen=True)
class VentaTPVEvent:
    id_ticket: str
    id_tienda: str
    id_articulo: str
    cantidad: int
    importe_total: float
    canal: str
    timestamp_creacion: str

    @staticmethod
    def create(id_tienda: str, id_articulo: str, cantidad: int, importe_total: float, canal: str) -> "VentaTPVEvent":
        return VentaTPVEvent(
            id_ticket=f"TCK-{uuid.uuid4().hex[:12].upper()}",
            id_tienda=id_tienda,
            id_articulo=id_articulo,
            cantidad=cantidad,
            importe_total=round(float(importe_total), 2),
            canal=canal,
            timestamp_creacion=datetime.now(timezone.utc).isoformat()
        )

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), ensure_ascii=False)

@dataclass(frozen=True)
class AlertaInventarioEvent:
    id_alerta: str
    id_articulo: str
    stock_estimado: int
    umbral_seguridad: int
    severidad: str
    motivo: str
    timestamp_creacion: str

    @staticmethod
    def create(id_articulo: str, stock_estimado: int, umbral_seguridad: int, motivo: str) -> "AlertaInventarioEvent":
        severidad = "CRITICA" if stock_estimado <= max(1, umbral_seguridad // 2) else "MEDIA"
        return AlertaInventarioEvent(
            id_alerta=f"ALT-{uuid.uuid4().hex[:10].upper()}",
            id_articulo=id_articulo,
            stock_estimado=int(stock_estimado),
            umbral_seguridad=int(umbral_seguridad),
            severidad=severidad,
            motivo=motivo,
            timestamp_creacion=datetime.now(timezone.utc).isoformat()
        )

    def to_json(self) -> str:
        return json.dumps(asdict(self), ensure_ascii=False)
