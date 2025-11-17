from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.data_set_date_time import DataSetDateTime
from ..models.mapping_type import MappingType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.data_column_extended_properties_type_0 import DataColumnExtendedPropertiesType0
    from ..models.data_table import DataTable
    from ..models.i_container import IContainer
    from ..models.i_site import ISite
    from ..models.type_ import Type


T = TypeVar("T", bound="DataColumn")


@_attrs_define
class DataColumn:
    site: ISite | Unset = UNSET
    container: IContainer | Unset = UNSET
    design_mode: bool | Unset = UNSET
    allow_db_null: bool | Unset = True
    auto_increment: bool | Unset = False
    auto_increment_seed: int | Unset = 0
    auto_increment_step: int | Unset = 1
    caption: None | str | Unset = UNSET
    column_name: None | str | Unset = ""
    prefix: None | str | Unset = ""
    data_type: Type | Unset = UNSET
    date_time_mode: DataSetDateTime | Unset = UNSET
    default_value: Any | Unset = UNSET
    expression: None | str | Unset = ""
    extended_properties: DataColumnExtendedPropertiesType0 | None | Unset = UNSET
    max_length: int | Unset = -1
    namespace: None | str | Unset = UNSET
    ordinal: int | Unset = UNSET
    read_only: bool | Unset = False
    table: DataTable | Unset = UNSET
    unique: bool | Unset = False
    column_mapping: MappingType | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.data_column_extended_properties_type_0 import DataColumnExtendedPropertiesType0

        site: dict[str, Any] | Unset = UNSET
        if not isinstance(self.site, Unset):
            site = self.site.to_dict()

        container: dict[str, Any] | Unset = UNSET
        if not isinstance(self.container, Unset):
            container = self.container.to_dict()

        design_mode = self.design_mode

        allow_db_null = self.allow_db_null

        auto_increment = self.auto_increment

        auto_increment_seed = self.auto_increment_seed

        auto_increment_step = self.auto_increment_step

        caption: None | str | Unset
        if isinstance(self.caption, Unset):
            caption = UNSET
        else:
            caption = self.caption

        column_name: None | str | Unset
        if isinstance(self.column_name, Unset):
            column_name = UNSET
        else:
            column_name = self.column_name

        prefix: None | str | Unset
        if isinstance(self.prefix, Unset):
            prefix = UNSET
        else:
            prefix = self.prefix

        data_type: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data_type, Unset):
            data_type = self.data_type.to_dict()

        date_time_mode: str | Unset = UNSET
        if not isinstance(self.date_time_mode, Unset):
            date_time_mode = self.date_time_mode.value

        default_value = self.default_value

        expression: None | str | Unset
        if isinstance(self.expression, Unset):
            expression = UNSET
        else:
            expression = self.expression

        extended_properties: dict[str, Any] | None | Unset
        if isinstance(self.extended_properties, Unset):
            extended_properties = UNSET
        elif isinstance(self.extended_properties, DataColumnExtendedPropertiesType0):
            extended_properties = self.extended_properties.to_dict()
        else:
            extended_properties = self.extended_properties

        max_length = self.max_length

        namespace: None | str | Unset
        if isinstance(self.namespace, Unset):
            namespace = UNSET
        else:
            namespace = self.namespace

        ordinal = self.ordinal

        read_only = self.read_only

        table: dict[str, Any] | Unset = UNSET
        if not isinstance(self.table, Unset):
            table = self.table.to_dict()

        unique = self.unique

        column_mapping: str | Unset = UNSET
        if not isinstance(self.column_mapping, Unset):
            column_mapping = self.column_mapping.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if site is not UNSET:
            field_dict["Site"] = site
        if container is not UNSET:
            field_dict["Container"] = container
        if design_mode is not UNSET:
            field_dict["DesignMode"] = design_mode
        if allow_db_null is not UNSET:
            field_dict["AllowDBNull"] = allow_db_null
        if auto_increment is not UNSET:
            field_dict["AutoIncrement"] = auto_increment
        if auto_increment_seed is not UNSET:
            field_dict["AutoIncrementSeed"] = auto_increment_seed
        if auto_increment_step is not UNSET:
            field_dict["AutoIncrementStep"] = auto_increment_step
        if caption is not UNSET:
            field_dict["Caption"] = caption
        if column_name is not UNSET:
            field_dict["ColumnName"] = column_name
        if prefix is not UNSET:
            field_dict["Prefix"] = prefix
        if data_type is not UNSET:
            field_dict["DataType"] = data_type
        if date_time_mode is not UNSET:
            field_dict["DateTimeMode"] = date_time_mode
        if default_value is not UNSET:
            field_dict["DefaultValue"] = default_value
        if expression is not UNSET:
            field_dict["Expression"] = expression
        if extended_properties is not UNSET:
            field_dict["ExtendedProperties"] = extended_properties
        if max_length is not UNSET:
            field_dict["MaxLength"] = max_length
        if namespace is not UNSET:
            field_dict["Namespace"] = namespace
        if ordinal is not UNSET:
            field_dict["Ordinal"] = ordinal
        if read_only is not UNSET:
            field_dict["ReadOnly"] = read_only
        if table is not UNSET:
            field_dict["Table"] = table
        if unique is not UNSET:
            field_dict["Unique"] = unique
        if column_mapping is not UNSET:
            field_dict["ColumnMapping"] = column_mapping

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_column_extended_properties_type_0 import DataColumnExtendedPropertiesType0
        from ..models.data_table import DataTable
        from ..models.i_container import IContainer
        from ..models.i_site import ISite
        from ..models.type_ import Type

        d = dict(src_dict)
        _site = d.pop("Site", UNSET)
        site: ISite | Unset
        if isinstance(_site, Unset):
            site = UNSET
        else:
            site = ISite.from_dict(_site)

        _container = d.pop("Container", UNSET)
        container: IContainer | Unset
        if isinstance(_container, Unset):
            container = UNSET
        else:
            container = IContainer.from_dict(_container)

        design_mode = d.pop("DesignMode", UNSET)

        allow_db_null = d.pop("AllowDBNull", UNSET)

        auto_increment = d.pop("AutoIncrement", UNSET)

        auto_increment_seed = d.pop("AutoIncrementSeed", UNSET)

        auto_increment_step = d.pop("AutoIncrementStep", UNSET)

        def _parse_caption(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        caption = _parse_caption(d.pop("Caption", UNSET))

        def _parse_column_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        column_name = _parse_column_name(d.pop("ColumnName", UNSET))

        def _parse_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prefix = _parse_prefix(d.pop("Prefix", UNSET))

        _data_type = d.pop("DataType", UNSET)
        data_type: Type | Unset
        if isinstance(_data_type, Unset):
            data_type = UNSET
        else:
            data_type = Type.from_dict(_data_type)

        _date_time_mode = d.pop("DateTimeMode", UNSET)
        date_time_mode: DataSetDateTime | Unset
        if isinstance(_date_time_mode, Unset):
            date_time_mode = UNSET
        else:
            date_time_mode = DataSetDateTime(_date_time_mode)

        default_value = d.pop("DefaultValue", UNSET)

        def _parse_expression(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        expression = _parse_expression(d.pop("Expression", UNSET))

        def _parse_extended_properties(data: object) -> DataColumnExtendedPropertiesType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                extended_properties_type_0 = DataColumnExtendedPropertiesType0.from_dict(data)

                return extended_properties_type_0
            except:  # noqa: E722
                pass
            return cast(DataColumnExtendedPropertiesType0 | None | Unset, data)

        extended_properties = _parse_extended_properties(d.pop("ExtendedProperties", UNSET))

        max_length = d.pop("MaxLength", UNSET)

        def _parse_namespace(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        namespace = _parse_namespace(d.pop("Namespace", UNSET))

        ordinal = d.pop("Ordinal", UNSET)

        read_only = d.pop("ReadOnly", UNSET)

        _table = d.pop("Table", UNSET)
        table: DataTable | Unset
        if isinstance(_table, Unset):
            table = UNSET
        else:
            table = DataTable.from_dict(_table)

        unique = d.pop("Unique", UNSET)

        _column_mapping = d.pop("ColumnMapping", UNSET)
        column_mapping: MappingType | Unset
        if isinstance(_column_mapping, Unset):
            column_mapping = UNSET
        else:
            column_mapping = MappingType(_column_mapping)

        data_column = cls(
            site=site,
            container=container,
            design_mode=design_mode,
            allow_db_null=allow_db_null,
            auto_increment=auto_increment,
            auto_increment_seed=auto_increment_seed,
            auto_increment_step=auto_increment_step,
            caption=caption,
            column_name=column_name,
            prefix=prefix,
            data_type=data_type,
            date_time_mode=date_time_mode,
            default_value=default_value,
            expression=expression,
            extended_properties=extended_properties,
            max_length=max_length,
            namespace=namespace,
            ordinal=ordinal,
            read_only=read_only,
            table=table,
            unique=unique,
            column_mapping=column_mapping,
        )

        return data_column
