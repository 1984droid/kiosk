from enum import Enum


class AssetManagementAssetType(str, Enum):
    FIXEDASSET = "FixedAsset"
    VEHICLE = "Vehicle"

    def __str__(self) -> str:
        return str(self.value)
