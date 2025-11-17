from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.schema_serialization_mode import SchemaSerializationMode
from ..models.serialization_format import SerializationFormat
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.culture_info import CultureInfo
    from ..models.data_set_extended_properties_type_0 import DataSetExtendedPropertiesType0
    from ..models.i_container import IContainer
    from ..models.i_site import ISite


T = TypeVar("T", bound="DataSet")


@_attrs_define
class DataSet:
    container: IContainer | Unset = UNSET
    design_mode: bool | Unset = UNSET
    remoting_format: SerializationFormat | Unset = UNSET
    schema_serialization_mode: SchemaSerializationMode | Unset = UNSET
    case_sensitive: bool | Unset = False
    default_view_manager: list[Any] | None | Unset = UNSET
    enforce_constraints: bool | Unset = True
    data_set_name: None | str | Unset = ""
    namespace: None | str | Unset = ""
    prefix: None | str | Unset = ""
    extended_properties: DataSetExtendedPropertiesType0 | None | Unset = UNSET
    has_errors: bool | Unset = UNSET
    is_initialized: bool | Unset = UNSET
    locale: CultureInfo | Unset = UNSET
    site: ISite | Unset = UNSET
    relations: list[Any] | None | Unset = UNSET
    tables: list[Any] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.data_set_extended_properties_type_0 import DataSetExtendedPropertiesType0

        container: dict[str, Any] | Unset = UNSET
        if not isinstance(self.container, Unset):
            container = self.container.to_dict()

        design_mode = self.design_mode

        remoting_format: str | Unset = UNSET
        if not isinstance(self.remoting_format, Unset):
            remoting_format = self.remoting_format.value

        schema_serialization_mode: str | Unset = UNSET
        if not isinstance(self.schema_serialization_mode, Unset):
            schema_serialization_mode = self.schema_serialization_mode.value

        case_sensitive = self.case_sensitive

        default_view_manager: list[Any] | None | Unset
        if isinstance(self.default_view_manager, Unset):
            default_view_manager = UNSET
        elif isinstance(self.default_view_manager, list):
            default_view_manager = self.default_view_manager

        else:
            default_view_manager = self.default_view_manager

        enforce_constraints = self.enforce_constraints

        data_set_name: None | str | Unset
        if isinstance(self.data_set_name, Unset):
            data_set_name = UNSET
        else:
            data_set_name = self.data_set_name

        namespace: None | str | Unset
        if isinstance(self.namespace, Unset):
            namespace = UNSET
        else:
            namespace = self.namespace

        prefix: None | str | Unset
        if isinstance(self.prefix, Unset):
            prefix = UNSET
        else:
            prefix = self.prefix

        extended_properties: dict[str, Any] | None | Unset
        if isinstance(self.extended_properties, Unset):
            extended_properties = UNSET
        elif isinstance(self.extended_properties, DataSetExtendedPropertiesType0):
            extended_properties = self.extended_properties.to_dict()
        else:
            extended_properties = self.extended_properties

        has_errors = self.has_errors

        is_initialized = self.is_initialized

        locale: dict[str, Any] | Unset = UNSET
        if not isinstance(self.locale, Unset):
            locale = self.locale.to_dict()

        site: dict[str, Any] | Unset = UNSET
        if not isinstance(self.site, Unset):
            site = self.site.to_dict()

        relations: list[Any] | None | Unset
        if isinstance(self.relations, Unset):
            relations = UNSET
        elif isinstance(self.relations, list):
            relations = self.relations

        else:
            relations = self.relations

        tables: list[Any] | None | Unset
        if isinstance(self.tables, Unset):
            tables = UNSET
        elif isinstance(self.tables, list):
            tables = self.tables

        else:
            tables = self.tables

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if container is not UNSET:
            field_dict["Container"] = container
        if design_mode is not UNSET:
            field_dict["DesignMode"] = design_mode
        if remoting_format is not UNSET:
            field_dict["RemotingFormat"] = remoting_format
        if schema_serialization_mode is not UNSET:
            field_dict["SchemaSerializationMode"] = schema_serialization_mode
        if case_sensitive is not UNSET:
            field_dict["CaseSensitive"] = case_sensitive
        if default_view_manager is not UNSET:
            field_dict["DefaultViewManager"] = default_view_manager
        if enforce_constraints is not UNSET:
            field_dict["EnforceConstraints"] = enforce_constraints
        if data_set_name is not UNSET:
            field_dict["DataSetName"] = data_set_name
        if namespace is not UNSET:
            field_dict["Namespace"] = namespace
        if prefix is not UNSET:
            field_dict["Prefix"] = prefix
        if extended_properties is not UNSET:
            field_dict["ExtendedProperties"] = extended_properties
        if has_errors is not UNSET:
            field_dict["HasErrors"] = has_errors
        if is_initialized is not UNSET:
            field_dict["IsInitialized"] = is_initialized
        if locale is not UNSET:
            field_dict["Locale"] = locale
        if site is not UNSET:
            field_dict["Site"] = site
        if relations is not UNSET:
            field_dict["Relations"] = relations
        if tables is not UNSET:
            field_dict["Tables"] = tables

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.culture_info import CultureInfo
        from ..models.data_set_extended_properties_type_0 import DataSetExtendedPropertiesType0
        from ..models.i_container import IContainer
        from ..models.i_site import ISite

        d = dict(src_dict)
        _container = d.pop("Container", UNSET)
        container: IContainer | Unset
        if isinstance(_container, Unset):
            container = UNSET
        else:
            container = IContainer.from_dict(_container)

        design_mode = d.pop("DesignMode", UNSET)

        _remoting_format = d.pop("RemotingFormat", UNSET)
        remoting_format: SerializationFormat | Unset
        if isinstance(_remoting_format, Unset):
            remoting_format = UNSET
        else:
            remoting_format = SerializationFormat(_remoting_format)

        _schema_serialization_mode = d.pop("SchemaSerializationMode", UNSET)
        schema_serialization_mode: SchemaSerializationMode | Unset
        if isinstance(_schema_serialization_mode, Unset):
            schema_serialization_mode = UNSET
        else:
            schema_serialization_mode = SchemaSerializationMode(_schema_serialization_mode)

        case_sensitive = d.pop("CaseSensitive", UNSET)

        def _parse_default_view_manager(data: object) -> list[Any] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                default_view_manager_type_0 = cast(list[Any], data)

                return default_view_manager_type_0
            except:  # noqa: E722
                pass
            return cast(list[Any] | None | Unset, data)

        default_view_manager = _parse_default_view_manager(d.pop("DefaultViewManager", UNSET))

        enforce_constraints = d.pop("EnforceConstraints", UNSET)

        def _parse_data_set_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        data_set_name = _parse_data_set_name(d.pop("DataSetName", UNSET))

        def _parse_namespace(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        namespace = _parse_namespace(d.pop("Namespace", UNSET))

        def _parse_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prefix = _parse_prefix(d.pop("Prefix", UNSET))

        def _parse_extended_properties(data: object) -> DataSetExtendedPropertiesType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                extended_properties_type_0 = DataSetExtendedPropertiesType0.from_dict(data)

                return extended_properties_type_0
            except:  # noqa: E722
                pass
            return cast(DataSetExtendedPropertiesType0 | None | Unset, data)

        extended_properties = _parse_extended_properties(d.pop("ExtendedProperties", UNSET))

        has_errors = d.pop("HasErrors", UNSET)

        is_initialized = d.pop("IsInitialized", UNSET)

        _locale = d.pop("Locale", UNSET)
        locale: CultureInfo | Unset
        if isinstance(_locale, Unset):
            locale = UNSET
        else:
            locale = CultureInfo.from_dict(_locale)

        _site = d.pop("Site", UNSET)
        site: ISite | Unset
        if isinstance(_site, Unset):
            site = UNSET
        else:
            site = ISite.from_dict(_site)

        def _parse_relations(data: object) -> list[Any] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                relations_type_0 = cast(list[Any], data)

                return relations_type_0
            except:  # noqa: E722
                pass
            return cast(list[Any] | None | Unset, data)

        relations = _parse_relations(d.pop("Relations", UNSET))

        def _parse_tables(data: object) -> list[Any] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tables_type_0 = cast(list[Any], data)

                return tables_type_0
            except:  # noqa: E722
                pass
            return cast(list[Any] | None | Unset, data)

        tables = _parse_tables(d.pop("Tables", UNSET))

        data_set = cls(
            container=container,
            design_mode=design_mode,
            remoting_format=remoting_format,
            schema_serialization_mode=schema_serialization_mode,
            case_sensitive=case_sensitive,
            default_view_manager=default_view_manager,
            enforce_constraints=enforce_constraints,
            data_set_name=data_set_name,
            namespace=namespace,
            prefix=prefix,
            extended_properties=extended_properties,
            has_errors=has_errors,
            is_initialized=is_initialized,
            locale=locale,
            site=site,
            relations=relations,
            tables=tables,
        )

        return data_set
