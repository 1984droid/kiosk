from enum import Enum


class TelematicPartner(str, Enum):
    CYNTRX = "CyntrX"
    GEOTAB = "GeoTab"
    RECORD360 = "Record360"
    SAMSARA = "Samsara"
    ZONAR = "Zonar"

    def __str__(self) -> str:
        return str(self.value)
